/**
 * HBNU-RF Members — 근태 신청 메일 알림 (Google Apps Script 웹 앱)
 *
 * 학생이 휴가·병가를 신청하거나 변경하면 members.html이 이 웹 앱으로 신청 내용을 보내고,
 * 이 스크립트가 결재 교수님께 메일을 보냅니다. 메일은 이 스크립트를 배포한 Google 계정에서 나갑니다.
 *
 * 설치 (한 번만):
 *  1. https://script.google.com 에서 새 프로젝트를 만들고 이 파일 내용을 붙여 넣습니다.
 *  2. 아래 KEY를 아무 긴 문자열로 바꾸고, RECIPIENTS의 메일 주소를 확인합니다.
 *  3. 배포 → 새 배포 → 유형: 웹 앱, 실행: 나, 액세스: 모든 사용자 → 배포 (처음에 권한 허용 필요).
 *  4. 나온 웹 앱 URL과 KEY를 leave-config.js의 NOTIFY_URL, NOTIFY_KEY에 넣습니다.
 */
const KEY = 'CHANGE-ME';
// 결재 교수 키 → 알림 받을 메일. 아무 주소로나 보낼 수 없도록 여기 적힌 곳으로만 보냅니다.
const RECIPIENTS = {
  ghjeong: 'gh.jeong@hanbat.ac.kr',
  dhlee: 'dhlee@hanbat.ac.kr',
  jhlee: 'jh.lee@hanbat.ac.kr',
};

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.key !== KEY) return out('bad key');
    const to = RECIPIENTS[d.to];
    if (!to) return out('bad recipient');
    // 같은 내용이 짧은 시간에 여러 번 오면 한 번만 보냅니다.
    const cache = CacheService.getScriptCache(), sig = Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.MD5, d.subject + d.body));
    if (cache.get(sig)) return out('dup');
    cache.put(sig, '1', 600);
    MailApp.sendEmail({ to, subject: String(d.subject).slice(0, 200), body: String(d.body).slice(0, 3000), name: 'HBNU-RF Members' });
    return out('ok');
  } catch (err) {
    return out('error');
  }
}
const out = s => ContentService.createTextOutput(s);
