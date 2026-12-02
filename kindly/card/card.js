// Kindly 카카오톡 공유 카드. 주소의 img(카카오 서버에 올린 이미지)와 k(종류)만 읽는다.
(function () {
  'use strict';
  var TITLES = {
    quote: '오늘의 문장이 도착했어요',
    post: '다정한 마음이 도착했어요',
    letter: '감사 편지가 도착했어요',
    journey: '다정한 여정을 마친 마음이에요'
  };
  var APP_STORE_URL = 'https://apps.apple.com/kr/app/id6819722166';
  var params = new URLSearchParams(location.search);

  var title = TITLES[params.get('k')];
  if (title) document.getElementById('title').textContent = title;

  // 다른 곳의 이미지를 Kindly 이름으로 보여 주지 않도록 카카오 이미지 서버만 받는다.
  var card = document.getElementById('card');
  var imageUrl = kakaoImageUrl(params.get('img'));
  if (imageUrl) {
    card.addEventListener('load', function () { card.hidden = false; });
    card.src = imageUrl;
  }

  if (/iPhone|iPad|iPod/i.test(navigator.userAgent)) {
    var cta = document.getElementById('cta');
    cta.href = APP_STORE_URL;
    cta.textContent = 'Kindly 앱 받기';
  }

  function kakaoImageUrl(value) {
    if (!value) return null;
    try {
      var url = new URL(value);
      var isKakao = url.protocol === 'https:' && /(^|\.)kakaocdn\.net$/.test(url.hostname);
      return isKakao ? url.href : null;
    } catch (e) {
      return null;
    }
  }
})();
