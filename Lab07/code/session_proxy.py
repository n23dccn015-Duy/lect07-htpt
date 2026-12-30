"""Mini demo ve consistency theo phien: Monotonic Reads va Read-Your-Writes.

Ba replica la 3 ban sao doc lap trong bo nho. Mang duoc mo phong bang
viec tri hoan sao chep va do tre khi proxy lay write set.
"""
from dataclasses import dataclass
from time import sleep


@dataclass(frozen=True)
class Write:
    source: int
    clock: tuple
    value: str
    label: str


def at_least(local, required):
    """So sanh vector theo tung thanh phan: local >= required."""
    return all(a >= b for a, b in zip(local, required))


def combine(a, b):
    """Gop hai vector bang max theo tung thanh phan."""
    return [max(x, y) for x, y in zip(a, b)]


class Replica:
    def __init__(self, index):
        self.index = index
        self.name = f"S{index + 1}"
        self.clock = [0, 0, 0]
        self.profile = "Chua cap nhat"
        self.history = []

    def write(self, value, label):
        self.clock[self.index] += 1
        change = Write(self.index, tuple(self.clock), value, label)
        self.history.append(change)
        self.profile = value
        print(f"[{self.name}] {label} ACK | Clock = {self.clock} | Name = '{value}'")
        return change

    def can_apply(self, change):
        # Mot write can cac write truoc do cua chinh source va cua cac node khac.
        return all(
            self.clock[i] >= change.clock[i] - (1 if i == change.source else 0)
            for i in range(3)
        )

    def apply(self, change):
        if self.clock[change.source] >= change.clock[change.source]:
            return False  # Da co ban ghi nay
        if not self.can_apply(change):
            return False  # Can nhan cac write phu thuoc truoc
        self.clock = combine(self.clock, change.clock)
        self.profile = change.value
        self.history.append(change)
        print(f"[{self.name}] Apply {change.label} tu S{change.source + 1} -> {self.clock}")
        return True


class SessionProxy:
    def __init__(self, replicas, delay=0.12):
        self.replicas = replicas
        self.v_read = [0, 0, 0]
        self.v_write = [0, 0, 0]
        self.delay = delay

    def _sync_if_stale(self, server, required):
        if at_least(server.clock, required):
            print(f"[PROXY] {server.name} da du phien ban {server.clock}, cho phep xu ly.")
            return
        print(f"[PROXY] STALE! {server.name} = {server.clock} < required {required}")
        print(f"[PROXY] Tam dung yeu cau va lay write set thieu tu cac replica khac...")
        # Snapshot tu cac node. Moi write co clock va source de kiem tra dependency.
        candidates = []
        seen = set()
        for peer in self.replicas:
            for change in peer.history:
                key = (change.source, change.clock[change.source])
                if key not in seen:
                    candidates.append(change)
                    seen.add(key)

        # Moi vong chi ap dung cac ban ghi da co du quan he nhan qua.
        while not at_least(server.clock, required):
            progressed = False
            for change in candidates:
                if server.can_apply(change) and server.clock[change.source] < change.clock[change.source]:
                    sleep(self.delay)  # Mo phong do tre truyen mang
                    progressed |= server.apply(change)
            if not progressed:
                raise RuntimeError("Khong tim thay du cac write set de dong bo")
        print(f"[PROXY] {server.name} da theo kip session: {server.clock}")

    def write(self, server, value, label):
        required = combine(self.v_read, self.v_write)
        print(f"[CLIENT] {label}: ghi '{value}' vao {server.name}")
        self._sync_if_stale(server, required)
        server.write(value, label)
        self.v_write = combine(self.v_write, server.clock)
        print(f"[CLIENT] V_write = {self.v_write}")
        print("[SYSTEM] Sao chep nen bi tri hoan, cac replica khac chua cap nhat.\n")

    def read(self, server, label):
        # V_read: Monotonic Reads; V_write: Read-Your-Writes.
        required = combine(self.v_read, self.v_write)
        print(f"[CLIENT] {label} tai {server.name} | Clock = {server.clock}")
        print(f"[PROXY] Check V_read={self.v_read}, V_write={self.v_write}")
        self._sync_if_stale(server, required)
        value = server.profile
        self.v_read = combine(self.v_read, server.clock)
        print(f"[{server.name}] {label} -> '{value}'")
        print(f"[CLIENT] V_read = {self.v_read}\n")
        return value
