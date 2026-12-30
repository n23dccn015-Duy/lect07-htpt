"""Chay demo 3 replica va 2 bao dam session consistency, khong co test suite."""
from session_proxy import Replica, SessionProxy


def main():
    print("=" * 64)
    print("LAB 07 - CLIENT-CENTRIC SESSION PROXY (SIMULATOR)")
    print("=" * 64)
    servers = [Replica(i) for i in range(3)]
    s1, s2, s3 = servers
    proxy = SessionProxy(servers, delay=0.12)
    print("Ban dau: S1, S2, S3 = [0, 0, 0], ten = 'Chua cap nhat'\n")

    print("--- PHAN A: READ-YOUR-WRITES ---")
    proxy.write(s1, "Alice", "W1")
    if proxy.read(s2, "R1") != "Alice":
        raise RuntimeError("R1 chua nhan duoc W1")
    print("=> Read-Your-Writes: R1 doc duoc 'Alice' sau khi proxy lay W1.\n")

    print("--- PHAN B: MONOTONIC READS ---")
    print("[SYSTEM] Mot nguoi dung khac cap nhat tai S2 sau W1.")
    s2.write("Alice Nguyen", "W2")
    print("[SYSTEM] Sao chep W2 den S1/S3 dang bi tri hoan.\n")
    previous = proxy.read(s2, "R2")
    if previous != "Alice Nguyen" or proxy.read(s3, "R3") != previous:
        raise RuntimeError("R2 va R3 chua cung nhan W2")
    print("=> Monotonic Reads: R3 khong quay ve phien ban cu hon R2.\n")

    print("--- PHAN C: CHUYEN REPLICA SAU KHI GHI ---")
    proxy.write(s3, "Alice Tran", "W3")
    if proxy.read(s1, "R4") != "Alice Tran":
        raise RuntimeError("R4 chua nhan duoc W3")
    print("=> Read-Your-Writes tiep tuc duoc giu khi doi tu S3 sang S1.\n")

    print("--- TRANG THAI CUOI CUNG ---")
    for node in servers:
        print(f"{node.name}: Clock={node.clock} | Name='{node.profile}'")
    print(f"Session: V_read={proxy.v_read} | V_write={proxy.v_write}")
    print("KET THUC DEMO - 2 BAO DAM SESSION DA DUOC MINH HOA")


if __name__ == "__main__":
    main()
