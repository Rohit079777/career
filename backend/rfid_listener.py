import os
import re
import time

import serial


UID_PATTERN = re.compile(r"^(?:[0-9A-F]{2})(?: [0-9A-F]{2})*$")
IGNORED_SERIAL_MESSAGES = {
    "RFID READY",
    "WAITING",
    "READY",
}


def _normalize_uid(raw_value):
    if not raw_value:
        return None

    line = raw_value.strip().upper()

    if line in IGNORED_SERIAL_MESSAGES:
        return None

    if line.startswith("UID:"):
        line = line.split(":", 1)[1].strip()
    elif line.startswith("CARD UID:"):
        line = line.split(":", 1)[1].strip()

    line = " ".join(line.replace("-", " ").split())

    if UID_PATTERN.fullmatch(line):
        return line

    compact = line.replace(" ", "")
    if len(compact) % 2 == 0 and re.fullmatch(r"[0-9A-F]+", compact):
        return " ".join(compact[i:i + 2] for i in range(0, len(compact), 2))

    return None


class RFIDReader:
    def __init__(self, port=None, baudrate=9600):
        self.port = port or os.getenv("RFID_PORT", "COM3")
        self.baudrate = baudrate
        self.ser = None

    def open(self):
        self.ser = serial.Serial(self.port, self.baudrate, timeout=1, write_timeout=1)
        self._wait_for_reader_ready()
        self.ser.reset_output_buffer()
        return self

    def _wait_for_reader_ready(self, timeout=5):
        start_time = time.time()

        while time.time() - start_time < timeout:
            if not self.ser.in_waiting:
                time.sleep(0.1)
                continue

            raw_line = self.ser.readline().decode("utf-8", errors="ignore").strip().upper()
            if raw_line in IGNORED_SERIAL_MESSAGES:
                return True

        return False

    def read_uid(self, timeout=5):
        start_time = time.time()

        while time.time() - start_time < timeout:
            if not self.ser.in_waiting:
                time.sleep(0.1)
                continue

            raw_line = self.ser.readline().decode("utf-8", errors="ignore").strip()
            uid = _normalize_uid(raw_line)

            if uid:
                return uid

        return None

    def read_and_validate(self, timeout=12):
        uid = self.read_uid(timeout=timeout)

        if uid:
            return {"uid": uid, "port": self.port, "error": None}

        return {
            "uid": None,
            "port": self.port,
            "error": f"Card UID not received from {self.port}. Tap the card after clicking the button.",
        }

    def send_feedback(self, status):
        if not self.ser or not self.ser.is_open:
            return False

        try:
            self.ser.write(f"{status.strip().upper()}\n".encode("utf-8"))
            self.ser.flush()
            time.sleep(1.2)
            return True
        except Exception:
            return False

    def close(self):
        if self.ser and self.ser.is_open:
            self.ser.close()


def read_rfid(port=None, baudrate=9600, timeout=5):
    reader = RFIDReader(port=port, baudrate=baudrate)

    try:
        reader.open()
        uid = reader.read_uid(timeout=timeout)

        if uid:
            return {"uid": uid, "port": reader.port, "error": None}

        return {
            "uid": None,
            "port": reader.port,
            "error": f"Card UID not received from {reader.port}. Tap the card after clicking the button.",
        }
    except PermissionError:
        return {
            "uid": None,
            "port": reader.port,
            "error": f"Could not open {reader.port}. Close Arduino IDE and try again.",
        }
    except Exception as exc:
        return {
            "uid": None,
            "port": reader.port,
            "error": f"RFID error on {reader.port}: {exc}",
        }
    finally:
        reader.close()


def send_rfid_feedback(status, port=None, baudrate=9600):
    reader = RFIDReader(port=port, baudrate=baudrate)

    try:
        reader.open()
        return reader.send_feedback(status)
    except Exception:
        return False
    finally:
        reader.close()


def listen_rfid(port=None, baudrate=9600, timeout=5):
    result = read_rfid(port=port, baudrate=baudrate, timeout=timeout)
    return result["uid"]
