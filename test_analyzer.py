import pytest
import os

def test_files_exist():
    assert os.path.exists('analyzer.py')
    assert os.path.exists('README.md')

def test_analyzer_import():
    import analyzer
    assert hasattr(analyzer, 'main')

def test_directory_not_empty():
    files = os.listdir('.')
    assert len(files) > 0
