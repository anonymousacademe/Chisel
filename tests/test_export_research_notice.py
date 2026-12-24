"""Until the research exporter has a screen, the ordinary export must say what it leaves out."""

from chisel.core.export.manuscript import RESEARCH_NOTICE, assemble
from chisel.core.project import Project


def test_a_research_export_says_what_is_missing(tmp_path):
    project = Project.create(tmp_path / "paper", "Paper", "research", "manuscript", "")
    assert assemble(project).messages()[0] == RESEARCH_NOTICE


def test_a_story_export_does_not(tmp_path):
    project = Project.create(tmp_path / "book", "Book")
    assert RESEARCH_NOTICE not in assemble(project).messages()
