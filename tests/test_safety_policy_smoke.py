PROTECTED_PROCESSES = {'systemd', 'init', 'sshd', 'dockerd', 'postgres'}


def is_safe_to_terminate(proc_name: str, pid: int) -> bool:
    if pid <= 1:
        return False
    return proc_name.lower() not in PROTECTED_PROCESSES


def test_protected_system_processes_never_terminated():
    assert not is_safe_to_terminate('systemd', 1)
    assert not is_safe_to_terminate('sshd', 412)
    assert is_safe_to_terminate('runaway_worker', 9821)
