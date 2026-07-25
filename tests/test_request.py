import unittest
from dataclasses import FrozenInstanceError, fields

from lumi_core.request.request import Request


class RequestTests(unittest.TestCase):
    def test_contains_only_expected_fields(self) -> None:
        self.assertEqual(
            [field.name for field in fields(Request)],
            ["objective", "context", "metadata"],
        )

    def test_is_frozen(self) -> None:
        request = Request("Objetivo", {}, {})

        with self.assertRaises(FrozenInstanceError):
            request.objective = "Outro objetivo"  # type: ignore[misc]

    def test_context_and_metadata_are_immutable_copies(self) -> None:
        context = {"source": "terminal"}
        metadata = {"priority": "normal"}
        request = Request("Objetivo", context, metadata)

        context["source"] = "alterado"
        metadata["priority"] = "alta"

        self.assertEqual(request.context["source"], "terminal")
        self.assertEqual(request.metadata["priority"], "normal")

        with self.assertRaises(TypeError):
            request.context["source"] = "alterado"  # type: ignore[index]

        with self.assertRaises(TypeError):
            request.metadata["priority"] = "alta"  # type: ignore[index]


if __name__ == "__main__":
    unittest.main()
