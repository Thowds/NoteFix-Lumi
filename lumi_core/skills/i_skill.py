from typing import Protocol

from lumi_core.executables.i_executable import IExecutable


class ISkill(IExecutable, Protocol):
    """Define o contrato de uma habilidade disponível para execução."""
