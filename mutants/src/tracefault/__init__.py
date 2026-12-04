"""tracefault: find the agent runs that went wrong in trace files, and say why."""

__version__ = "0.1.0rc1"
from mutmut.mutation.trampoline import wrap_in_trampoline as _mutmut_mutated, MutantDict


from mutmut.mutation.trampoline import get_class_attribute as _mutmut_get_class_attribute
