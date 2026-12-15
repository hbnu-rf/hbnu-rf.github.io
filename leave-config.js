/* 휴가·병가 신청 페이지의 Firebase 연결 정보.
   Firebase 콘솔 → 프로젝트 설정 → 내 앱(웹)에서 복사한 값을 넣습니다.
   이 값들은 공개되어도 괜찮은 식별자이며, 실제 접근 제한은 firestore.rules가 담당합니다. */
window.FB_CONFIG = {
  apiKey: "AIzaSyANQrA3gK9PmHYcc5RoHVxDJOzlGPF1WP0",
  authDomain: "hbnu-rf-leave.firebaseapp.com",
  projectId: "hbnu-rf-leave",
  storageBucket: "hbnu-rf-leave.firebasestorage.app",
  messagingSenderId: "545311465866",
  appId: "1:545311465866:web:4948b5f41c6d22b1356873"
};

/* 근태 신청 메일 알림: scripts/notify.gs를 Google Apps Script 웹 앱으로 배포한 주소와 키.
   키는 공개돼도 괜찮게 만들었습니다 (메일은 스크립트에 적힌 교수님 세 분 주소로만 갑니다). */
window.NOTIFY_URL = 'https://script.google.com/macros/s/AKfycbyx1Jk-CCgnfr78Y5_BNdvrrltQd1Ybu0bFZ6zgeC689-MEsYnfqPoqxa4jNFlRSU3K9g/exec';
window.NOTIFY_KEY = 'bfLWa-MK_kcYzFKTHhQXOQJ9XKYrAiFV';
