# SPDX-License-Identifier: MIT
from lxml import html

from dosagelib.plugins.webtoons import WebToons

SAMPLE_ONGOING_HTML = """
<html><body>
  <div id="_asideDetail"><p class="day_info">EVERY FRIDAY</p></div>
  <div class="detail_list_area">
    <ul id="_listUl" class="detail_list">
      <li class="_episodeItem detail_list_item" id="episode_404" data-episode-no="404">
        <a href="/en/canvas/alloy-comics/ep/viewer?title_no=747447&amp;episode_no=404">Ep 404</a>
      </li>
    </ul>
  </div>
</body></html>
"""

SAMPLE_COMPLETED_HTML = """
<html><body>
  <div id="_asideDetail"><p class="day_info"><span class="txt_ico_completed">COMPLETED</span></p></div>
  <div class="detail_list_area">
    <ul id="_listUl" class="detail_list">
      <li class="_episodeItem detail_list_item" id="episode_14" data-episode-no="14">
        <a href="/en/romance/age-matters/ep/viewer?title_no=1364&amp;episode_no=14">Ep 14</a>
      </li>
    </ul>
  </div>
</body></html>
"""


def test_webtoons_starter_parses_current_episode_and_ongoing(monkeypatch):
    scraper = WebToons('AlloyComics', 'canvas/alloy-comics', 747447)
    monkeypatch.setattr(scraper, 'getPage', lambda _url: html.fromstring(SAMPLE_ONGOING_HTML))
    url = scraper.starter()
    assert url.endswith('&episode_no=404')
    assert scraper.endOfLife is False


def test_webtoons_starter_detects_completed_comic(monkeypatch):
    scraper = WebToons('AgeMatters', 'romance/age-matters', 1364)
    monkeypatch.setattr(scraper, 'getPage', lambda _url: html.fromstring(SAMPLE_COMPLETED_HTML))
    url = scraper.starter()
    assert url.endswith('&episode_no=14')
    assert scraper.endOfLife is True
