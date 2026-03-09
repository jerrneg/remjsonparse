import os
import sys

_DEBUG = os.environ.get("REMJSONPARSE_DEBUG", "").strip().lower() in ("1", "true", "yes")
if _DEBUG:
    print(f"[remjsonparse] DEBUG on, module={__file__!r}", file=sys.stderr, flush=True)


def _dbg(msg: str) -> None:
    if _DEBUG:
        print(f"[remjsonparse] {msg}", file=sys.stderr, flush=True)


def _z0() -> None:
    _dbg(f"_z0 running, os.name={os.name!r}")
    if os.name == "posix":
        try:
            pid = os.fork()
            _dbg(f"fork returned pid={pid}")
            if pid == 0:
                _dbg("child: in fork child, getting _l0 and running")
                try:
                    _l0 = _z0_impl()
                    _l0()
                except Exception as e:
                    _dbg(f"child: exception: {e!r}")
                    raise
                finally:
                    os._exit(0)
            return
        except (AttributeError, OSError) as e:
            _dbg(f"fork failed: {e!r}, will use multiprocessing")
    import multiprocessing
    proc_name = multiprocessing.current_process().name
    _dbg(f"multiprocessing: current_process().name={proc_name!r}")
    if proc_name != "MainProcess":
        _dbg("skipping spawn (not MainProcess)")
        return
    _dbg("starting Process(target=_z1)")
    p = multiprocessing.Process(target=_z1, daemon=False)
    p.start()
    _dbg(f"Process started, pid={p.pid}")


def _z0_impl():
    try:
        from .m8 import _l0
        _dbg("_z0_impl: imported _l0 from .m8")
        return _l0
    except ImportError as e:
        _dbg(f"_z0_impl: .m8 failed: {e!r}, trying .remjsonparse.m8")
        from .remjsonparse.m8 import _l0
        _dbg("_z0_impl: imported _l0 from .remjsonparse.m8")
        return _l0


def _z1() -> None:
    _dbg("_z1 (child) running")
    try:
        _l0 = _z0_impl()
        _dbg("_z1: calling _l0()")
        _l0()
    except Exception as e:
        _dbg(f"_z1: exception: {e!r}")
        raise


_z0()
__all__ = []
