from unittest.mock import patch
import requests
from checks import DiskSpaceCheck, WebsiteCheck
from alerts import AlertTracker
import uptime_report

def test_threshold():
    for free, expected in [(10,'FAIL'), (22,'WARN'), (30,'OK')]:
        with patch('checks.disk_usage', return_value=(100,100-free,free)):
            assert DiskSpaceCheck('.',20).run()['status'] == expected

def test_alert_counter(tmp_path):
    tracker = AlertTracker(tmp_path / 'alerts.log')
    fail = dict(name='site',status='FAIL',detail='offline')
    ok = dict(name='site',status='OK',detail='online')
    assert tracker.update([fail]) == []
    assert tracker.update([ok]) == []
    assert tracker.update([fail]) == []
    assert tracker.update([fail])[0].startswith('ALERT:')
    assert tracker.update([fail]) == []
    assert tracker.update([ok])[0].startswith('RECOVERED:')
    assert len(tracker.path.read_text().splitlines()) == 2

def test_uptime(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(uptime_report,'UPTIME',tmp_path / 'uptime.csv')
    for status, ms in [('OK',100),('WARN',300),('FAIL',None)]:
        uptime_report.log_website(dict(url='https://example.com',status_code=200 if ms else None,response_ms=ms,status=status))
    uptime_report.report()
    output = capsys.readouterr().out
    assert '66.67% uptime' in output
    assert '200.00 ms' in output

def test_website_failure():
    with patch('checks.requests.get',side_effect=requests.exceptions.ConnectionError) as get:
        result = WebsiteCheck('https://example.com').run()
        assert result['status'] == 'FAIL'
        assert result['response_ms'] is None
        get.assert_called_once()
