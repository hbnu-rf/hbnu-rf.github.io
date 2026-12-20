/* 영어 화면(/en/...)용 번역.
   - 한국어 화면에서는 아무 일도 하지 않는다.
   - 화면에 그려진 한국어 글자를 아래 표(T)와 규칙(R)으로 바꾼다. 표에 없는 문장은 한국어로 남는다.
   - 새 문구가 생기면 T 에 "한국어": "English" 한 줄을 추가하면 된다. */
(function () {
  if (!/^\/en(\/|$)/.test(location.pathname)) return;
  document.documentElement.lang = 'en';

  const T = {
    // 머리말·바닥글
    'HBNU-RF Group 홈': 'HBNU-RF Group home', '주 메뉴': 'Main menu', '바닥 메뉴': 'Footer menu',
    '구성원 전용 페이지 (로그인)': 'Members only (sign-in)', '구성원 전용 페이지': 'Members only',
    '국립한밭대학교 · 대전광역시 유성구 동서대로 125': 'Hanbat National University · 125 Dongseo-daero, Yuseong-gu, Daejeon, Korea',
    '닫기': 'Close', '한국어': '한국어',
    // 첫 화면
    '국립한밭대학교 · 모바일융합공학과 · 반도체시스템공학과': 'Hanbat National University · Mobile Convergence Engineering · Semiconductor System Engineering',
    '5G·6G·IoT와 위성통신을 위한 RF 송수신기와 RF 집적회로를 설계합니다. GaAs·GaN MMIC와 빔포밍 IC부터 양자컴퓨터용 극저온 Cryo-CMOS 회로까지 칩과 시스템을 함께 다룹니다.':
      'We design RF transceivers and RF integrated circuits for 5G, 6G, IoT and satellite communications, from GaAs/GaN MMICs and beamforming ICs to cryogenic CMOS circuits for quantum computers, working on both chips and systems.',
    '대학원·학부연구생 모집': 'Join our group', '연구 분야 보기': 'Our research',
    '스미스 차트: 트랜지스터 5 Ω을 50 Ω에 정합': 'Smith chart: matching a 5 Ω transistor to 50 Ω',
    '정합 회로: 트랜지스터, 직렬 L, 병렬 C, 안테나': 'Matching network: transistor, series L, shunt C, antenna',
    '직렬 인덕터 L': 'Series inductor L', '병렬 커패시터 C': 'Shunt capacitor C',
    '트랜지스터 5 Ω': 'Transistor 5 Ω', '트랜지스터': 'Transistor', '안테나': 'Antenna',
    '직접 해보기': 'Try it', '과': ' and ', '로 점을 가운데 ◎(50 Ω)에 보내 보세요': ': steer the dot to the center ◎ (50 Ω)',
    '안테나로 가는 출력': 'Power delivered to the antenna',
    '지금은 출력의 67%가 반사돼 되돌아가요.': 'Right now 67% of the power is reflected back.',
    '점선을 따라가 보세요.': 'Follow the dotted line.', '거의 다 왔어요! 조금만 더 가운데로.': 'Almost there! A little closer to the center.',
    '정합 성공! 출력이 거의 다 안테나로 가요.': 'Matched! Nearly all the power reaches the antenna.', '이런 회로를 연구해요 →': 'This is what we research →',
    '지도교수': 'Faculty', '연구원': 'Members', '구성원': 'Members', '저널 논문': 'Journal papers', '특허 출원·등록': 'Patents', '연구 과제': 'Projects',
    '자세히 →': 'More →', '전체 보기 →': 'View all →', '전체 성과 →': 'All publications →', '전체 소식 →': 'All news →',
    'GaAs·GaN 공정 기반': 'GaAs & GaN processes', 'PA, LNA, 리미터 설계': 'PA, LNA and limiter design',
    '5G·위성통신용': 'For 5G & satellite links', '위상변위기, 빔포밍 IC 설계': 'Phase shifters & beamforming ICs',
    '양자컴퓨터용': 'For quantum computers', '극저온 CMOS 회로 설계': 'Cryogenic CMOS circuits',
    '산업 현장용': 'For industry', '레이더, 초음파, RF 센서 개발': 'Radar, ultrasonic & RF sensors',
    '설계하고 제작한 칩과 모듈': 'Photos and specs of', '개를 사진과 사양으로 볼 수 있습니다.': ' chips and modules we designed and fabricated.',
    '예정': 'Upcoming', '진행 중': 'Ongoing', '지난 일정': 'Past', '예정된 일정이 없습니다.': 'No upcoming events.',
    '접기': 'Show less',
    // 지원 기관
    '과학기술정보통신부': 'Ministry of Science and ICT', '교육부': 'Ministry of Education', '중소벤처기업부': 'Ministry of SMEs and Startups',
    '산업통상자원부': 'Ministry of Trade, Industry and Energy', '한국연구재단': 'National Research Foundation of Korea',
    '정보통신기획평가원': 'IITP', '한국산업기술진흥원': 'KIAT', '나노종합기술원': 'National NanoFab Center',
    '대전·세종·충남 지역혁신플랫폼': 'Daejeon–Sejong–Chungnam Regional Innovation Platform', '대전테크노파크': 'Daejeon Technopark',
    '충북지역산업진흥원': 'Chungbuk Regional Industry Promotion Agency', '한국여성과학기술인육성재단': 'WISET',
    '한국산학연협회': 'Korea Association of Industry, Academy and Research Institute', '씨앤테크 (C&TECH)': 'C&TECH', 'STS반도체통신': 'STS Semiconductor & Telecommunications',
    '국방과학연구소': 'Agency for Defense Development', '한국전자통신연구원': 'ETRI',
    // 연구 분야
    '세 교수의 전문 분야가 하나의 RF 시스템으로 이어집니다. 소자 공정(GaAs·GaN·CMOS)에서 회로, 모듈, 응용 시스템까지 학생이 한 연구실 안에서 경험할 수 있도록 구성했습니다.':
      'The expertise of our three faculty members connects into one RF system. Students can work across the whole chain in a single group: device processes (GaAs, GaN, CMOS), circuits, modules and application systems.',
    'RF 전력증폭기 · 프런트엔드 MMIC': 'RF Power Amplifiers · Front-End MMICs',
    'GaAs pHEMT와 GaN 공정으로 송신단 전력증폭기(PA)와 수신단 저잡음증폭기(LNA), 스위치, 리미터를 설계하고 측정합니다.':
      'We design and measure transmit power amplifiers (PAs), receive low-noise amplifiers (LNAs), switches and limiters in GaAs pHEMT and GaN processes.',
    '적응형 바이어스·적응형 결합 전력증폭기': 'Adaptive-bias and adaptive-combining power amplifiers',
    '6–18 GHz 쇼트키 다이오드 리미터, 고출력 SPDT 스위치': '6–18 GHz Schottky-diode limiters and high-power SPDT switches',
    '0.15 µm GaAs 광대역 LNA (NF 1 dB 내외)': '0.15 µm GaAs wideband LNAs (NF around 1 dB)',
    '밀리미터파 · 빔포밍 IC': 'mmWave · Beamforming ICs',
    '5G NR 28/37 GHz 이중대역 프런트엔드와 위상변위기, Upper-mid band E-MIMO 기지국 빔포밍 모듈, 위성 NB-IoT용 L대역 빔포밍 프런트엔드를 연구합니다.':
      'We work on 5G NR 28/37 GHz dual-band front-ends and phase shifters, upper-mid-band E-MIMO base-station beamforming modules, and L-band beamforming front-ends for satellite NB-IoT.',
    '주파수 재구성 이중대역 빔포밍 프런트엔드 IC': 'Frequency-reconfigurable dual-band beamforming front-end ICs',
    '가변이득 위상변위기': 'Variable-gain phase shifters',
    'Upper-mid band E-MIMO 빔포밍 모듈 (IITP)': 'Upper-mid-band E-MIMO beamforming module (IITP)',
    '위성 NB-IoT(NB-NTN) 단말용 L대역 빔포밍 프런트엔드 (RIIA)': 'L-band beamforming front-end for satellite NB-IoT (NB-NTN) terminals (RIIA)',
    'Cryo-CMOS · 양자컴퓨터용 극저온 집적회로': 'Cryo-CMOS · Cryogenic ICs for Quantum Computers',
    '양자컴퓨터의 큐비트를 제어하고 판독하려면 극저온(수 K)에서 동작하는 회로가 필요합니다. 극저온 환경에 맞춘 CMOS 회로를 설계하고, 그 기반이 되는 CMOS RF 송수신기 기술을 함께 연구합니다.':
      'Controlling and reading out qubits requires circuits that operate at cryogenic temperatures of a few kelvin. We design CMOS circuits for this environment together with the underlying CMOS RF transceiver technology.',
    '큐비트 제어·판독용 극저온 CMOS 회로 (중점 연구 방향)': 'Cryogenic CMOS circuits for qubit control and readout (key direction)',
    '극저온 GaAs LNA·PA 등 극저온 프런트엔드 회로': 'Cryogenic front-end circuits such as cryogenic GaAs LNAs and PAs',
    'IoT용 저전력 다중모드 CMOS PA와 선형화 기법': 'Low-power multimode CMOS PAs and linearization for IoT',
    '180 nm CMOS 플랫폼 설계 인력 양성 (NNFC)': '180 nm CMOS platform design workforce program (NNFC)',
    'RF·초음파 응용 시스템': 'RF & Ultrasonic Application Systems',
    '초음파 구동회로, 레이더, 금속탐지기, RF 신호 기반 고장 예측처럼 RF 기술을 실제 제품과 산업 문제에 적용합니다.':
      'We apply RF technology to real products and industrial problems: ultrasonic drivers, radar, metal detectors and RF-signal-based fault prediction.',
    '고효율 광대역 초음파 전력증폭기·구동회로': 'High-efficiency wideband ultrasonic power amplifiers and drivers',
    'RF 기술 휴대용 금속탐지기': 'Handheld metal detector using RF technology',
    '솔더 접합부 균열 감시 온칩 센서, RF 신호 기반 결함 진단': 'On-chip sensors for solder-joint crack monitoring; RF-signal-based fault diagnosis',
    '산학협력': 'Industry collaboration',
    // 칩
    '교수진이 설계해 제작하고 논문으로 발표한 칩과 모듈입니다. 사진을 누르면 크게 볼 수 있고, 논문 제목을 누르면 원문 페이지가 열립니다.':
      'Chips and modules designed, fabricated and published by our faculty. Click a photo to enlarge it, or a paper title to open the paper.',
    '해당하는 칩이 없습니다.': 'No chips in this category.', '칩 사진 크게 보기': 'Enlarge chip photo',
    '한국정보기술학회논문지': 'Journal of KIIT', '한국전자파학회논문지': 'Journal of KIEES',
    '대한전자공학회논문지': 'Journal of IEIE', '전자공학회논문지': 'Journal of IEIE',
    '임베디드 시스템의 클럭 보상을 위한 RC 필터 기반의 주파수 검출기': 'RC-filter-based frequency detector for clock compensation in embedded systems',
    '비선형 DAC를 이용한 Ka 대역 가변 이득 위상천이기': 'Ka-band variable-gain phase shifter using a nonlinear DAC',
    // 구성원
    '세 교수가 한 연구실에서 학생을 함께 지도합니다. 소자·회로·시스템을 아우르는 공동 연구로 학생은 여러 교수의 지도를 함께 받습니다.':
      'Three faculty members advise students together in one group. Through joint research spanning devices, circuits and systems, students learn from several advisors.',
    '교수 · 모바일융합공학과': 'Professor · Dept. of Mobile Convergence Engineering',
    '부교수 · 반도체시스템공학과': 'Associate Professor · Dept. of Semiconductor System Engineering',
    '조교수 · 반도체시스템공학과': 'Assistant Professor · Dept. of Semiconductor System Engineering',
    'RF 전력증폭기': 'RF power amplifiers', '마이크로파 모듈': 'Microwave modules', '초음파 응용': 'Ultrasonic applications', '레이더 시스템': 'Radar systems',
    '차세대 무선통신용 RF 회로·시스템': 'RF circuits & systems for next-generation wireless', 'GaAs·GaN 전력증폭기': 'GaAs & GaN power amplifiers',
    'CMOS PA 선형화': 'CMOS PA linearization', 'RF 신호 기반 결함 진단': 'RF-signal-based fault diagnosis',
    '6G·위성 탑재체용 GaAs·GaN MMIC': 'GaAs & GaN MMICs for 6G and satellite payloads', 'CMOS RF 송수신기': 'CMOS RF transceivers', '밀리미터파 IC': 'mmWave ICs',
    '교수 페이지 →': 'Faculty page →',
    '박사과정': 'Ph.D. students', '석사과정': 'M.S. students', '석박사통합과정': 'Integrated M.S.–Ph.D. students', '학부연구생': 'Undergraduate researchers',
    '스터디 그룹': 'Study group', '미정': 'TBD', '졸업생': 'Alumni', '졸업생 ': 'Alumni ', '명 보기': ' — show', '명 접기': ' — hide',
    '박사 졸업': 'Ph.D. alumni', '석사 졸업': 'M.S. alumni', '학사 졸업': 'B.S. alumni',
    '디에스전자': 'DS Electronics', '덕산넵코어스': 'Duksan Navcours',
    // 교수 페이지
    '인용 · 전체 논문 목록': 'Citations · full publication list', '연구실 성과에서 보기': 'View in group publications',
    '저널 · 학회 · 특허 · 저자 역할': 'Journals · conferences · patents · author roles', '연구 실적 한눈에 보기': 'Research record at a glance',
    '논문 · 특허 · 과제': 'Papers · patents · projects', '이메일': 'Email', '전화': 'Phone', '연구실': 'Office',
    '경력 · 학력': 'Career & Education', '최근 논문 · 특허': 'Recent papers & patents', '저널 · 국제': 'Intl. journal', '저널 · 국내': 'Domestic journal', '국제학회': 'Intl. conference', '국내학회': 'Domestic conference', '특허': 'Patent',
    '교신저자': 'Corresponding author', '공동저자': 'Co-author', '제1저자': 'First author',
    '기간': 'Period', '기관': 'Agency', '과제명': 'Project', '교수 (역할)': 'Faculty (role)', '책임': 'PI', '공동': 'Co-PI', '참여': 'Participant',
    '국립한밭대학교 교수': 'Professor, Hanbat National University', '국립한밭대학교 부교수': 'Associate Professor, Hanbat National University',
    '국립한밭대학교 조교수': 'Assistant Professor, Hanbat National University', '한남대학교 조교수': 'Assistant Professor, Hannam University',
    '국방과학연구소(ADD) 선임연구원': 'Senior Researcher, Agency for Defense Development (ADD)',
    'KAIST 정보전자연구소 연수연구원': 'Postdoctoral Researcher, Information & Electronics Research Institute, KAIST',
    'Skyworks Solutions, PA·FEM 설계': 'Skyworks Solutions, PA & FEM design',
    'Georgia Tech, Microwaves Applications Group': 'Georgia Tech, Microwaves Applications Group',
    'KAIST 전기 및 전자공학 박사': 'Ph.D. in Electrical Engineering, KAIST', 'KAIST 전기 및 전자공학 석사': 'M.S. in Electrical Engineering, KAIST',
    'KAIST 전기 및 전자공학 학사': 'B.S. in Electrical Engineering, KAIST',
    '삼성전자 System LSI, 셀룰러·커넥티비티 RFIC, TRx1 파트장': 'Samsung Electronics System LSI, cellular & connectivity RFIC, TRx1 part leader',
    // 과제명 (교수 페이지)
    '180nm CMOS 플랫폼 활용 대학 반도체 설계인력 양성': 'University semiconductor design workforce training on a 180 nm CMOS platform',
    '위성 NB-IoT(NB-NTN) 단말용 L대역 빔포밍 프론트엔드 시스템 설계 및 상용 부품 기반 기준 시스템 구축': 'L-band beamforming front-end design for satellite NB-IoT (NB-NTN) terminals and a COTS-based reference system',
    'X-band 대역 10W GaN 기반 전력증폭기 개발': '10 W X-band GaN power amplifier',
    'RF 기술을 활용한 휴대용 금속탐지기 개발': 'Handheld metal detector using RF technology',
    'Upper-mid band E-MIMO 기지국 안테나 빔포밍 모듈 개발': 'Upper-mid-band E-MIMO base-station antenna beamforming module',
    'GaAs MMIC X-Band LNA 개발': 'GaAs MMIC X-band LNA', 'GaAs MMIC X-Band PA 개발': 'GaAs MMIC X-band PA',
    'DMS용 비대칭 고전압 RF파형 발생 전원의 개발': 'Asymmetric high-voltage RF waveform power supply for DMS',
    'GaN MMIC Ku Band PA 구조연구': 'GaN MMIC Ku-band PA architecture study', 'GaN MMIC X Band PA 구조연구': 'GaN MMIC X-band PA architecture study',
    '고효율의 초음파형 무화기를 이용한 가정용 수경재배 장치 개발': 'Home hydroponic system with a high-efficiency ultrasonic atomizer',
    '초음파 수술기 시제품 제작': 'Ultrasonic surgical device prototype',
    '바이폴라 병용 초음파 수술기 제너레이터 회로의 개발': 'Generator circuit for a combined bipolar ultrasonic surgical device',
    '다중주파수 초음파 세척기용 고효율 고출력 광대역 구동회로 개발': 'High-efficiency, high-power wideband driver for multi-frequency ultrasonic cleaners',
    '고효율 광대역 초음파 전력증폭기 연구': 'High-efficiency wideband ultrasonic power amplifiers',
    '세계 최초 적응형 바이어스를 적용한 최대 분무량 초음파 구동회로 개발': 'Maximum-output ultrasonic atomizer driver with adaptive bias (world first)',
    'IoT기술을 기반으로 한 복합형 실내공기 개선장치 개발': 'IoT-based combined indoor air-quality improvement device',
    '30W급 600cc/h 이상 고효율 초음파 구동회로 개발': '30 W, 600 cc/h+ high-efficiency ultrasonic driver',
    '주파수 호핑기법을 기반으로 한 초음파식 녹조제거 장치 개발': 'Ultrasonic algae-removal device using frequency hopping',
    '수조 일체형 초음파 가습기의 수위 센서 기능이 포함된 초음파 진동자 구동 회로': 'Ultrasonic transducer driver with water-level sensing for tank-integrated humidifiers',
    '인덕터 및 트랜스포머 3차원 시뮬레이션 및 검증': '3-D simulation and verification of inductors and transformers',
    'MYDP(Mobility Display Port) 표준을 만족하는 광케이블용 광트랜시버칩 개발': 'Optical transceiver chip for MyDP (Mobility DisplayPort) optical cables',
    'SOI LDMOS 공정을 이용한 GSM/EDGE용 Low-band Power Amp 연구': 'GSM/EDGE low-band power amplifier in SOI LDMOS',
    '조명용 스마트 드라이버 칩 및 고방열 SiP 개발': 'Smart lighting driver chip and high-heat-dissipation SiP',
    '도로교통시설물의 내부결함을 검출하기 위한 이동형 비접촉 고정밀 투과영상 탐지시스템 개발': 'Mobile non-contact high-resolution imaging system for detecting internal defects in road structures',
    '액티브 광케이블(AOC)을 위한 10Gbps급 광트랜시버칩 개발': '10 Gb/s optical transceiver chip for active optical cables (AOC)',
    '광대역 GaAs 분산 전력증폭기 설계': 'Wideband GaAs distributed power amplifier',
    '고이득 GaAs 버퍼 증폭기 개발': 'High-gain GaAs buffer amplifier', '광대역 고이득 GaAs 버퍼 증폭기': 'Wideband high-gain GaAs buffer amplifier',
    'X대역 Discrete GaN 소자 기반 전력증폭기 모듈 개발': 'X-band power amplifier module using discrete GaN devices',
    '저전력/저지연 V2X 멀티미디어 통신을 위한 코딩 기법 연구': 'Coding techniques for low-power, low-latency V2X multimedia communication',
    'IoT를 위한 저전력 다중모드 RF CMOS 전력증폭기': 'Low-power multimode RF CMOS power amplifier for IoT',
    '스마트 저전력 IoT 장치 연동 기술 개발': 'Interworking technology for smart low-power IoT devices',
    // 모집
    '함께 연구할 사람을 찾습니다': 'We are looking for new members',
    'RF 회로와 시스템에 관심 있는 석사과정 학생과 학부연구생을 언제나 환영합니다. 관심 분야를 정하지 못했어도 괜찮습니다. 들어온 뒤 교수님과 함께 주제를 정합니다.':
      'Master\u2019s students and undergraduate researchers interested in RF circuits and systems are always welcome. It is fine if you have not chosen a topic yet; you will decide it together with the faculty after joining.',
    '교수님께 문의': 'Contact the faculty',
    '· PA, LNA, 스위치, 리미터 MMIC 설계와 측정': '· PA, LNA, switch and limiter MMIC design and measurement',
    '· 밀리미터파 빔포밍 IC, CMOS RF 송수신기': '· mmWave beamforming ICs and CMOS RF transceivers',
    '· 회로 시뮬레이션, PCB 모듈, 측정 실습부터 시작': '· Start with hands-on circuit simulation, PCB modules and measurement',
    '· 저학년 대상 RF 기초 스터디': '· RF fundamentals study group for first- and second-year students',
    '정광현 부교수': 'Assoc. Prof. Gwanghyeon Jeong', '이재훈 조교수': 'Asst. Prof. Jaehun Lee',
    '국립한밭대학교 · 대전광역시 유성구 동서대로 125 · 연구실 N4-413, N8-308-1 ·': 'Hanbat National University · 125 Dongseo-daero, Yuseong-gu, Daejeon, Korea · Labs N4-413, N8-308-1 ·',
    '· 모바일융합공학과 · 반도체시스템공학과': '· Mobile Convergence Engineering · Semiconductor System Engineering',
    '학회 출장, 스승의 날, 송년회처럼 연구실에서 함께한 순간들입니다. 사진을 누르면 크게 볼 수 있습니다.': 'Conference trips, Teachers\' Day and year-end parties: moments we shared as a lab. Click a photo to enlarge it.',
    '지도에서 보기': 'View on map', '연구실 N4-413, N8-308-1 ·': 'Labs N4-413, N8-308-1 ·', '구성원 전용 페이지': 'Members only', '모바일융합공학과': 'Mobile Convergence Engineering',
    '반도체시스템공학과': 'Dept. of Semiconductor System Engineering', '모바일융합공학과': 'Dept. of Mobile Convergence Engineering', '국립한밭대학교': 'Hanbat National University', '부교수': 'Associate Professor', '조교수': 'Assistant Professor',
    'Word로 저장': 'Save as Word', '텍스트 복사': 'Copy text', '인쇄 · PDF': 'Print · PDF',
    // 연구 성과 · 과제 · 소식 · 실적 보고서 화면의 메뉴와 표시
    '저널': 'Journals', '특허': 'Patents', '수상': 'Awards', '초청강연': 'Invited talks', '저서': 'Books', '강연·저서': 'Talks & books',
    '수상·강연·저서': 'Awards, talks & books', '국제 저널': 'Intl. journals', '국내 저널': 'Domestic journals',
    '막대를 누르면 그 해만 보기': 'Click a bar to show that year only', '전체 종류': 'All types', '준비 중': 'In preparation',
    '전체 교수': 'All faculty', '전체 기간': 'All years', '국제 · 국내 전체': 'Intl. & domestic', 'Q2 이상': 'Q2 or better',
    '역할 전체': 'All roles', '제1 · 교신저자': 'First / corresponding', '연도별 연구 성과': 'Publications by year',
    '연구 성과 검색': 'Search publications', '제목 · 저자 · 학술지 검색 (예: GaN, Doherty, LNA)': 'Search title, author or venue (e.g. GaN, Doherty, LNA)',
    '맨 위로': 'Back to top', '펼치기 →': 'Expand →', '접기 ↑': 'Collapse ↑', '해당 항목이 없습니다.': 'No matching items.',
    '해당 과제가 없습니다.': 'No matching projects.', '해당 기간의 과제가 없습니다.': 'No projects in this period.',
    '진행 예정': 'Upcoming', '추가 예정': 'To be added', '논문 보기 ↗': 'View paper ↗', '사진 보기': 'View photos',
    '이전 사진': 'Previous photo', '다음 사진': 'Next photo', '최근 3년': 'Last 3 years', '최근 5년': 'Last 5 years', '최근 10년': 'Last 10 years',
    '시작 연도': 'Start year', '끝 연도': 'End year', '국내': 'Domestic', '국제': 'International', '제1발명자': 'First inventor',
    '연구책임자': 'PI', '공동연구원': 'Co-PI', '참여연구원': 'Participant', '연구과제': 'Projects',
    '연구과제 (수행 · 완료)': 'Projects (ongoing & completed)', '연구과제 (진행 예정)': 'Projects (upcoming)',
    '없음': 'none', '전체': 'All', '복사됨 ✓': 'Copied ✓', '진행 중': 'Ongoing', '완료': 'Completed',
    '연구 성과': 'Publications', '연구 과제': 'Projects', '소식': 'News', '세미나': 'Seminars', '갤러리': 'Gallery',
    '등록': 'Granted', '출원': 'Filed', 'PCT 출원': 'PCT filed', '학술지': 'Journal', '학회': 'Conference',
    '자세히 보기 →': 'Learn more →', '← 연구 분야': '← Research', '전체 과제 →': 'All projects →', '이 분야에서 배우는 것': 'What you will learn',
    '이 분야로 지원하기': 'Apply for this area', '갤러리 →': 'Gallery →', '수상 전체 보기 →': 'All awards →',
    // 모집: 배우는 일·공정·졸업생·지원서
    '연구 주제마다 배우는 일이 조금씩 다릅니다. 들어와서 한 가지를 깊게 하고, 칩 설계부터 측정까지 한 흐름을 직접 해 봅니다.': 'Each topic teaches slightly different skills. You go deep on one and carry a full flow yourself, from chip design to measurement.',
    'RF 프런트엔드 MMIC': 'RF front-end MMICs', 'GaAs·GaN 공정으로 PA·LNA·스위치·리미터 설계': 'Design PAs, LNAs, switches and limiters in GaAs and GaN',
    '레이아웃과 전자기 시뮬레이션': 'Layout and electromagnetic simulation', 'S-파라미터·출력·잡음지수 측정': 'Measure S-parameters, output power and noise figure',
    'CMOS 위상변위기·가변이득증폭기 설계': 'Design CMOS phase shifters and variable-gain amplifiers', '이중대역 프런트엔드와 배열 모듈': 'Dual-band front-ends and array modules', '밀리미터파 측정': 'mmWave measurement',
    'Cryo-CMOS · RF 송수신기': 'Cryo-CMOS · RF transceivers', 'CMOS RF 송수신기 회로': 'CMOS RF transceiver circuits', '극저온 환경의 회로 동작': 'Circuit behavior at cryogenic temperatures', '저전력 IoT PA와 선형화': 'Low-power IoT PAs and linearization',
    'RF · 초음파 응용 시스템': 'RF & ultrasonic systems', 'PCB 모듈과 구동회로 설계': 'Design PCB modules and driver circuits', '레이더·센서 시스템 시제품': 'Prototype radar and sensor systems', '산학 과제로 실제 제품 개발': 'Build real products through industry projects',
    '칩 갤러리 →': 'Chip gallery →', '교수진이 지금까지 설계해 제작한 칩의 공정입니다. 학생도 이 공정들로 설계해 볼 수 있습니다.': 'Processes in which our faculty have designed and fabricated chips. Students can design in these processes too.',
    'PCB 모듈': 'PCB modules', 'CMOS (14 nm–0.18 µm, SOI 포함)': 'CMOS (14 nm–0.18 µm, incl. SOI)',
    '졸업생 →': 'Alumni →', '졸업생이 진학하거나 취업한 곳입니다.': 'Where our alumni went after graduating.', '아직 없습니다.': 'None yet.',
    '학부연구생, 대학원 진학, 스터디 그룹 모두 이 양식으로 지원할 수 있습니다. 보내면 교수님께 바로 전달되고, 교수님이 이메일로 연락드립니다.': 'Apply here for undergraduate research, graduate study or the study group. Your application goes straight to the faculty, who will reply by email.',
    '이름': 'Name', '소속 (학과·학년 또는 학교)': 'Affiliation (department and year, or school)', '연락처 (선택)': 'Phone (optional)',
    '지원 구분': 'Applying for', '희망 지도교수': 'Preferred advisor', '정하지 않음': 'No preference', '박사과정': 'Ph.D. program', '기타·문의': 'Other / question',
    '관심 분야 (여러 개 가능)': 'Interests (choose any)', '자기소개와 궁금한 점': 'About you and your questions',
    '관심 있는 분야, 들은 과목, 하고 싶은 연구, 궁금한 점을 자유롭게 적어 주세요.': 'Tell us your interests, courses taken, research you would like to do, and any questions.',
    '개인정보 수집·이용 안내': 'Privacy notice',
    '— 수집 항목: 이름, 소속, 이메일, 연락처(선택), 자기소개 · 목적: 지원 검토와 연락 · 보관: 검토가 끝난 뒤 1년까지 보관하고 파기하며, 요청하면 바로 지웁니다. 동의하지 않을 수 있으나, 그 경우 양식으로 지원할 수 없습니다(이메일 문의는 가능).': '— We collect your name, affiliation, email, phone (optional) and introduction to review your application and contact you. We keep them for up to one year after review and then delete them, or immediately on request. You may decline, but then you cannot apply through this form (you can still email us).',
    '위 내용에 동의합니다': 'I agree to the above', '지원서 보내기': 'Send application', '지원서 쓰기': 'Apply now', '교수님께 이메일': 'Email the faculty',
    // 소식 (구글 사이트에서 오는 문장: 새 소식은 매주 작업 때 추가)
    '허윤아, 서강영, 손민성 학생이 "2026 전파 및 무선통신 학술대회"에서 "우수논문상"을 수상하였습니다. 축하합니다!': 'Yunah Heo, Kang-yeong Seo and Min-sung Son received the Best Paper Award at the 2026 Conference on Radio and Wireless Communications. Congratulations!',
    '"2026 한국전자파학회 하계학술대회"에서 "김정헌, 조성훈 : 우수설계상 / 조성훈: 우수논문상"을 수상하였습니다. 축하합니다!': 'At the 2026 KIEES Summer Conference, Jeongheon Kim and Seong-hun Jo received the Best Design Award, and Seong-hun Jo received the Best Paper Award. Congratulations!',
    '정광현 교수님께서 부교수로 승진임용되셨습니다. 축하드립니다!': 'Prof. Gwanghyeon Jeong has been promoted to Associate Professor. Congratulations!',
    '이재훈 교수님께서 HBNU-RF GROUP에 합류하셨습니다. 환영합니다!': 'Prof. Jaehun Lee has joined HBNU-RF Group. Welcome!',
    '이동호 교수님께서 "(2025 우수교수상)한밭혁신상", 정광현 교수님께서 "(2025 우수교수상)한밭창의상"을 받으셨습니다. 축하드립니다!': 'Prof. Dong-Ho Lee received the Hanbat Innovation Award and Prof. Gwanghyeon Jeong the Hanbat Creativity Award (2025 Excellent Faculty Awards). Congratulations!',
    '시스템 기반 초고주파 집적회로 설계 교육': 'System-based microwave IC design course',
    '180nm CMOS 아날로그 회로 설계 실습': '180 nm CMOS analog circuit design lab',
    '180nm CMOS 디지털 회로 설계 실습': '180 nm CMOS digital circuit design lab',
  };

  // 숫자·이름이 들어가는 문장
  const R = [
    [/^(.+) 칩 사진$/, '$1 die photo'],
    [/^(.+) 사진 크게 보기$/, 'Enlarge photo: $1'],
    [/^논문 · 성과 (\d+) →$/, 'Publications $1 →'],
    [/^(.+)의 논문 · 성과 \((\d+)\)$/, 'Publications of $1 ($2)'],
    [/^(\d+)건$/, '$1'],
    [/^검색 “(.+)”$/, 'Search “$1”'],
    [/^· (\d+)편$/, (m, n) => `· ${n} papers`],
    [/^(\d+)번째 사진$/, 'Photo $1'],
    [/^진행 예정 (\d+)건 별도$/, 'plus $1 upcoming'],
    [/^(\d{4})년$/, '$1'],
    [/^(\d{4})년 (\d+)건$/, '$1: $2'],
    [/^(\d{4})년 · (.+)$/, (m, y, l) => y + ' · ' + l.split(', ').map(x => { const k = x.match(/^(.+?) (\d+)$/); return k ? (T[k[1]] || k[1]) + ' ' + k[2] : (T[x] || x); }).join(', ')],
    [/^\(국제 (\d+) · 국내 (\d+)\)$/, '(Intl. $1 · Domestic $2)'],
    [/^(\d{4}) · (\d+)개 행사$/, (m, y, n) => `${y} · ${n} event${n === '1' ? '' : 's'}`],
    [/^(\d+)장$/, (m, n) => `${n} photo${n === '1' ? '' : 's'}`],
    [/^(진행 예정|진행 중|완료) · (\d+)$/, (m, a, n) => `${T[a]} · ${n}`],
    [/^· (.+)$/, (m, x) => T[x] ? '· ' + T[x] : m],
    [/^(특허) · (국내|국제)$/, (m, a, b) => `Patent · ${T[b]}`],
    [/^(등록|출원|PCT 출원) · (.+)$/, (m, a, b) => `${T[a]} · ${b}`],
    [/^· ([A-Za-z&][^·]*?) · (.+)$/, (m, ag, t) => T[t] ? `· ${ag} · ${T[t]}` : m],
    [/^← (.+) 교수 페이지$/, (m, n) => NAME[n] ? `← Prof. ${NAME[n]}\u2019s page` : m],
    [/^(.+) 교수 연구 실적$/, (m, n) => NAME[n] ? `Research record · Prof. ${NAME[n]}` : m],
    [/^(.+) 교수 역할$/, (m, n) => NAME[n] ? `Role of Prof. ${NAME[n]}` : m],
    [/^(박사|석사|학사) 졸업 →$/, (m, d) => ({ '박사': 'Ph.D.', '석사': 'M.S.', '학사': 'B.S.' })[d] + ' →'],
    [/^칩 (\d+)개$/, (m, n) => n === '1' ? '1 chip' : n + ' chips'],
    [/^· (\d{4}) 기준$/, '· as of $1'],
    [/^더 보기 \((-?\d+)개 남음\)$/, 'Show more ($1 left)'],
    [/^이전 소식 더 보기 \((\d+)개\)$/, 'Older news ($1)'],
    [/^JCR (\d{4}) JIF 사분위 \(학술지가 속한 분야 중 최고 순위 기준\)$/, 'JCR $1 JIF quartile (best category of the journal)'],
    [/^(\d{4}\.\d{2})~ (.+)$/, (m, d, c) => `${d}– ${T[c] || c}`],
    [/^(.+) 교수$/, (m, n) => NAME[n] ? 'Prof. ' + NAME[n] : m],
    [/^(.+) 교수 페이지$/, (m, n) => NAME[n] ? `Prof. ${NAME[n]}\u2019s page` : m],
  ];

  let NAME = null; // 한국어 이름 → 영어 이름 (data.js 에서 만듦)
  function names() {
    NAME = { '이동호': 'Dong-Ho Lee', '정광현': 'Gwanghyeon Jeong', '이재훈': 'Jaehun Lee' };
    const D = window.D || {};
    const pairs = [...(D.members || []).map(m => [m[1], m[2]]), ...(D.alumni || []).map(m => [m[2], m[3]])];
    for (let [ko, en] of pairs) {
      if (en && en.includes(',')) en = en.split(',').map(x => x.trim()).reverse().join(' '); // 'Kim, Jeongheon' → 'Jeongheon Kim'
      if (ko && en && /[가-힣]/.test(ko) && !/[가-힣]/.test(en)) {
        NAME[ko] = en;
        const given = ko.length >= 3 ? ko.slice(1) : null; // 사진 대신 보이는 이름(윤아 → Yunah)
        if (given && !T[given]) T[given] = en.split(/\s+/)[0];
      }
    }
  }
  const nameRe = () => new RegExp(Object.keys(NAME).filter(k => k !== '__d').sort((a, b) => b.length - a.length).join('|'), 'g');
  let NRE = null;

  const H = /[가-힣]/;
  // 여러 조각으로 된 표시줄(예: '제1저자 0 · 교신저자 9', '최근 5년 (2022년 1월 ~ 2026년 현재) · 부교수 · …')
  const P = [
    [/최근 (\d+)년/g, 'Last $1 years'], [/(\d{4})년 (\d{1,2})월/g, (m, y, mo) => ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][mo - 1] + ' ' + y],
    [/(\d{4})년 현재/g, '$1 (present)'], [/(\d{4})년/g, '$1'], [/진행 예정 (\d+)건 별도/g, 'plus $1 upcoming'],
    [/JCR (Q\d) \((\d{4}) 기준\)/g, 'JCR $1 (as of $2)'], [/(\d+)건/g, '$1'],
    [/제1저자/g, 'First author'], [/교신저자/g, 'Corresponding'], [/제1발명자/g, 'First inventor'], [/연구책임자/g, 'PI'],
    [/공동연구원/g, 'Co-PI'], [/참여연구원/g, 'Participant'], [/진행 예정/g, 'upcoming'],
    [/등록/g, 'Granted'], [/출원/g, 'Filed'], [/국제/g, 'Intl.'], [/국내/g, 'Domestic'], [/공동/g, 'Co-PI'], [/참여/g, 'Participant'],
    [/부교수/g, 'Associate Professor'], [/조교수/g, 'Assistant Professor'], [/교수/g, 'Professor'],
  ];
  function phrases(t) {
    let x = t;
    for (const k of Object.keys(T).filter(k => k.length > 3 && x.includes(k)).sort((a, b) => b.length - a.length)) x = x.split(k).join(T[k]);
    for (const [re, to] of P) x = x.replace(re, to);
    return x.replace(/Professor 페이지/g, 'page');
  }
  function tr(s) {
    const t = s.trim();
    if (!t || !H.test(t)) return null;
    let out = T[t];
    if (out === undefined) for (const [re, to] of R) if (re.test(t)) { const x = t.replace(re, to); if (x !== t) { out = x; break; } }
    if (out === undefined && NAME[t]) out = NAME[t];
    if (out === undefined && NRE) { const x = t.replace(NRE, n => NAME[n]); if (x !== t && !H.test(x)) out = x; }
    if (out === undefined) { const x = phrases(t); if (x !== t && !H.test(x)) out = x; }
    if (out === undefined || out === t) return null;
    return s.replace(t, out);
  }
  const ATTR = ['title', 'aria-label', 'alt', 'placeholder'];
  function run(root) {
    if (!NAME || (!NAME.__d && window.D)) { names(); NAME.__d = !!window.D; NRE = nameRe(); }
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const todo = [];
    let n;
    while ((n = w.nextNode())) {
      const p = n.parentElement;
      if (p && p.closest('script,style,[data-no-tr]')) continue;
      const v = tr(n.nodeValue);
      if (v !== null) todo.push([n, v]);
    }
    for (const [n, v] of todo) n.nodeValue = v;
    const els = root.querySelectorAll ? [root, ...root.querySelectorAll('[title],[aria-label],[alt],[placeholder],a[href]')] : [];
    for (const e of els) {
      if (!e.getAttribute) continue;
      for (const k of ATTR) { const v = e.getAttribute(k); if (v && H.test(v)) { const x = tr(v); if (x !== null) e.setAttribute(k, x); } }
      // 사이트 안 링크는 영어 주소로
      if (e.tagName === 'A' && e.id !== 'lang-btn') {
        const h = e.getAttribute('href');
        if (h && /^\/(?!en\/|members\.html|leave\.html|assets\/|photos\/|gallery\/)/.test(h) && !/\.[a-z0-9]+$/i.test(h)) e.setAttribute('href', '/en' + h);
      }
    }
  }
  // 번역하지 않은 한국어 제목(국내 논문·특허·행사 등) 옆에 (in Korean) 표시
  const MARK = '.hl-aw .an, .hl-sl figcaption, .pub .t, .rp li, #news-list li, #home-news li, #gal-grid .cap, #lb-t, table.stack td:nth-child(3), .ck .src, .pm li';
  const st = document.createElement('style');
  st.textContent = '.ink{font-size:.78em;font-weight:500;color:var(--ink2,#666);font-style:normal;margin-left:.35em;white-space:nowrap}#lb-t .ink{color:inherit;opacity:.7}';
  document.head.appendChild(st);
  function mark(root) {
    const els = root.matches && root.matches(MARK) ? [root] : [];
    if (root.querySelectorAll) els.push(...root.querySelectorAll(MARK));
    for (const e of els) {
      if (e.querySelector(':scope > .ink, :scope .ink')) continue;
      const w = document.createTreeWalker(e, NodeFilter.SHOW_TEXT); let n, ko = false;
      while ((n = w.nextNode())) if (H.test(n.nodeValue) && !(n.parentElement && n.parentElement.closest('.kind,.tg,.tag,.b'))) { ko = true; break; }
      if (!ko) continue;
      const tag = document.createElement('span'); tag.className = 'ink'; tag.textContent = '(in Korean)';
      const ttl = e.querySelector(':scope > a.pl, :scope > b, :scope > span:not(.d):not(.kind)');
      if (e.matches('.pub .t') && ttl) ttl.after(tag); else e.appendChild(tag);
    }
  }
  window.I18N = r => { run(r); mark(r); };
  // 나중에 그려지는 부분(필터, 더 보기, 팝업)도 바로 번역
  let busy = false;
  new MutationObserver(ms => {
    if (busy) return; busy = true;
    try { for (const m of ms) for (const a of m.addedNodes) { const el = a.nodeType === 1 ? a : a.parentElement; if (!el || (el.classList && el.classList.contains('ink'))) continue; run(el); mark(el); const box = el.closest && el.closest(MARK); if (box && box !== el) mark(box); } }
    finally { busy = false; }
  }).observe(document.documentElement, { childList: true, subtree: true });
})();
