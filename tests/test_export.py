from modules.export_manager import export_project_zip

def test_export():
    data=export_project_zip({'name':'Demo','recipe':{},'storyboard':[]})
    assert data[:2] == b'PK'
