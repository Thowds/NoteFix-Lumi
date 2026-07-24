from typing import Protocol

from lumi_core.executables.i_executable import IExecutable


class IAgent(IExecutable, Protocol):
    """Define o contrato de um agente coordenado pela Lumi Core."""
