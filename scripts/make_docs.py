#!/usr/bin/env python3
"""docs/ 의 소개 · 지원 · 개인정보 페이지를 만든다 (GitHub Pages).

한국어는 docs/, 나머지 언어는 docs/<언어>/. 글은 모두 TEXT[언어] 한 곳에 있다.
언어를 더하려면 TEXT 에 사전 하나와 scripts/privacy-kit.<언어>.html 을 더한다.

    python3 scripts/make_docs.py
"""
from pathlib import Path

REPO = 'UKTransit'
# 자료 출처 표기는 원문 그대로 둔다. 공식 앱이 아니라는 문장만 언어마다 쓴다(TEXT 의 unofficial).
CREDIT = 'Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019].'
MAIL = '<a href="mailto:leeo@kakao.com">leeo@kakao.com</a>'

TEXT = {
 'ko': {
  'dir': '', 'name': '한국어', 'app': '영국길찾기',
  'tagline': '런던 지하철, 어느 행선지를 타야 할까',
  'headline': '런던 지하철, 전광판의 행선지로 알려 드려요',
  'lead': '출발역과 도착역을 고르면 타는 노선과 전광판에 뜨는 행선지를 알려 드립니다.',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Morden via Bank 를 타세요',
  'icon_alt': '영국길찾기 앱 아이콘', 'nav_label': '페이지', 'lang_label': '언어',
  'home': '홈', 'support': '지원', 'privacy': '개인정보 처리방침',
  'contact': f'궁금한 점이나 틀린 역 정보는 {MAIL} 으로 보내 주세요.',
  'credit_title': '자료 출처',
  'unofficial': '이 앱은 Transport for London 의 공식 앱이 아닙니다.',
  'features': [('전광판 그대로', '런던 지하철은 같은 승강장에 행선지가 다른 열차가 옵니다. 내 역에 가는 열차의 행선지를 전광판에 뜨는 영어 그대로 보여 드립니다.'),
               ('갈라지는 노선', '노던 라인처럼 중간에 갈라지는 노선은 어느 쪽을 거쳐 가는 열차인지까지 알려 드립니다.'),
               ('노선과 지도', '지하철과 DLR, 엘리자베스 라인, 오버그라운드까지 노선 19개와 역 428곳을 노선 색 그대로 목록과 지도에서 볼 수 있습니다.'),
               ('인터넷 없이', '노선 정보가 앱 안에 있어 지하에서도 길을 찾습니다.')],
  'support_lead': '자주 묻는 질문을 먼저 확인해 보세요.',
  'faq': [('어느 열차를 타야 하나요?', '출발역과 도착역을 고르면 타는 노선과 전광판에 뜨는 행선지를 알려 드립니다. 노던 라인처럼 갈라지는 노선은 Bank 경유인지 Charing Cross 경유인지도 함께 나옵니다.'),
          ('"이 역까지만 가는 열차도 돼요"는 무엇인가요?', '끝까지 가지 않고 중간에서 끝나는 열차도 내릴 역을 지나면 타도 됩니다. 그런 행선지를 함께 보여 드립니다.'),
          ('시간이 실제와 달라요', '걸리는 시간은 역 사이 거리로 어림한 값입니다. 실제 시간표와 운행 상황은 역의 안내를 따라 주세요.'),
          ('요금은 안 나오나요?', '아직 없습니다. 요금은 다음 업데이트에 넣을 예정입니다.'),
          ('공사나 운행 변경도 알려 주나요?', '아니요. 실시간 운행 정보는 다루지 않습니다. 주말과 밤에는 운행이 바뀔 수 있으니 역의 안내를 함께 확인해 주세요.'),
          ('인터넷이 없어도 되나요?', '네. 노선과 역 정보가 앱 안에 들어 있어 길찾기는 인터넷 없이 됩니다. 지도 탭의 배경 지도만 인터넷이 필요합니다.'),
          ('역이나 노선이 틀렸어요', '앱의 정보 탭에서 의견 보내기로 알려 주시거나 메일로 보내 주시면 다음 업데이트에 고치겠습니다.')],
  'privacy_desc': '영국길찾기는 개인정보를 모으지 않습니다.',
  'privacy_lead': '영국길찾기는 계정, 광고, 추적이 없습니다. 위치와 카메라도 쓰지 않습니다.',
  'privacy_cards': [('위치 · 카메라', '이 앱은 위치와 카메라를 쓰지 않습니다. 권한을 묻지 않습니다.'),
                    ('기기에 남는 것', '마지막으로 고른 출발역과 도착역, 마지막으로 본 탭이 기기 안에 남습니다. 앱을 지우면 함께 지워집니다.'),
                    ('지도', '지도 탭은 Apple 지도를 씁니다. 지도를 그리는 데 필요한 요청은 Apple 의 개인정보 처리방침을 따릅니다.'),
                    ('의견 보내기', '앱에서 의견을 보내면 그 내용을 받습니다. 답장받을 이름과 이메일은 적었을 때만 받으며, 답하는 데만 씁니다.'),
                    ('바뀔 때', '이 방침이 바뀌면 이 페이지에 먼저 알립니다.', '시행일: 2026년 12월 30일')],
 },
 'en': {
  'dir': 'en/', 'name': 'English', 'app': 'UK Transit',
  'tagline': 'London trains, by the destination on the sign',
  'headline': 'Know which London train is yours',
  'lead': 'Pick two stations and see the line to take and the destination shown on the platform sign.',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Take the Morden via Bank train',
  'icon_alt': 'UK Transit app icon', 'nav_label': 'Pages', 'lang_label': 'Language',
  'home': 'Home', 'support': 'Support', 'privacy': 'Privacy Policy',
  'contact': f'Questions or wrong station info? Email {MAIL}.',
  'credit_title': 'Data sources',
  'unofficial': 'This app is not an official Transport for London app.',
  'features': [('Matches the platform sign', 'In London, trains to different destinations share one platform. The app shows the destinations that reach your stop, worded as they appear on the sign.'),
               ('Branching lines', 'Where a line splits, like the Northern line, the app also tells you which branch the train must run via.'),
               ('Lines and map', 'Browse 19 lines and 428 stations in their line colours, including the DLR, the Elizabeth line and the Overground, as a list or on a map.'),
               ('Works offline', 'Network data is stored in the app, so it works underground.')],
  'support_lead': 'Check the common questions first.',
  'faq': [('Which train should I take?', 'Pick where you start and where you are going. The app shows the line to take and the destination shown on the platform sign. On lines that split, like the Northern line, it also says whether the train must run via Bank or via Charing Cross.'),
          ('What does "Trains that end at these stations work too" mean?', 'Some trains stop short of the end of the line. If they still pass your stop, you can board them. The app lists those destinations as well.'),
          ('The times do not match reality', 'Journey times are estimates based on the distance between stations. For real timetables and service changes, follow the notices in the station.'),
          ('Does it show fares?', 'Not yet. Fares are planned for a later update.'),
          ('Does it know about closures or service changes?', 'No. The app has no live service information. Service can change at night and on weekends, so check station notices too.'),
          ('Does it work offline?', 'Yes. Lines and stations are stored in the app, so route finding works without a connection. Only the background map in the Map tab needs the internet.'),
          ('A station or line is wrong', 'Send feedback from the About tab in the app, or email us, and it will be fixed in the next update.')],
  'privacy_desc': 'UK Transit does not collect personal information.',
  'privacy_lead': 'UK Transit has no accounts, no ads and no tracking. It does not use your location or camera.',
  'privacy_cards': [('Location and camera', 'This app does not use your location or camera, and never asks for those permissions.'),
                    ('What stays on your device', 'The last stations you picked and the last tab you viewed stay on your device. Deleting the app removes them.'),
                    ('Maps', "The Map tab uses Apple Maps. Requests needed to draw the map are covered by Apple's privacy policy."),
                    ('Sending feedback', 'When you send feedback from the app, we receive what you wrote. A name and email are received only if you enter them, and are used only to reply.'),
                    ('Changes', 'If this policy changes, this page is updated first.', 'Effective: December 30, 2026')],
 },
 'ja': {
  'dir': 'ja/', 'name': '日本語', 'app': 'イギリス路線ナビ',
  'tagline': 'ロンドン地下鉄、どの行き先に乗ればいい？',
  'headline': 'ロンドン地下鉄を、案内板の行き先でご案内',
  'lead': '出発駅と到着駅を選ぶと、乗る路線と案内板に表示される行き先がわかります。',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Morden via Bank に乗ります',
  'icon_alt': 'イギリス路線ナビのアプリアイコン', 'nav_label': 'ページ', 'lang_label': '言語',
  'home': 'ホーム', 'support': 'サポート', 'privacy': 'プライバシーポリシー',
  'contact': f'ご質問や駅情報の誤りは {MAIL} までお知らせください。',
  'credit_title': 'データの出典',
  'unofficial': 'このアプリは Transport for London の公式アプリではありません。',
  'features': [('案内板の表示そのまま', 'ロンドンの地下鉄では、同じホームに行き先の違う列車がやって来ます。目的の駅に行く列車の行き先を、案内板に出る英語の表記のまま表示します。'),
               ('枝分かれする路線', 'Northern line のように途中で分かれる路線では、どちらを経由する列車かまでお伝えします。'),
               ('路線とマップ', '地下鉄に DLR、Elizabeth line、Overground を加えた19路線、428駅を、路線カラーのままリストとマップで見られます。'),
               ('オフラインで使える', '路線のデータはアプリに入っているので、地下でもルートを調べられます。')],
  'support_lead': 'まずはよくある質問をご確認ください。',
  'faq': [('どの列車に乗ればいいですか？', '出発駅と到着駅を選ぶと、乗る路線と案内板に表示される行き先がわかります。Northern line のように分かれる路線では、Bank 経由か Charing Cross 経由かもあわせて表示します。'),
          ('「この駅止まりの列車でも大丈夫です」とは？', '終点まで行かず途中の駅で終わる列車でも、降りる駅を通るなら乗って大丈夫です。そうした行き先もあわせて表示します。'),
          ('所要時間が実際と違います', '所要時間は駅間の距離から計算した目安です。実際の時刻表や運行状況は、駅の案内に従ってください。'),
          ('運賃は表示されますか？', 'まだ対応していません。今後のアップデートで追加する予定です。'),
          ('工事や運行の変更はわかりますか？', 'いいえ。リアルタイムの運行情報は扱っていません。週末や夜間は運行が変わることがあるので、駅の案内もあわせてご確認ください。'),
          ('インターネットがなくても使えますか？', 'はい。路線と駅のデータはアプリに入っているので、ルート検索は通信なしで使えます。インターネットが必要なのは、マップタブの背景地図だけです。'),
          ('駅や路線が間違っています', 'アプリの情報タブからご意見を送るか、メールでお知らせください。次のアップデートで修正します。')],
  'privacy_desc': 'イギリス路線ナビは個人情報を収集しません。',
  'privacy_lead': 'イギリス路線ナビには、アカウントも広告もトラッキングもありません。位置情報とカメラも使いません。',
  'privacy_cards': [('位置情報とカメラ', 'このアプリは位置情報とカメラを使いません。許可を求めることもありません。'),
                    ('端末に残るもの', '最後に選んだ出発駅と到着駅、最後に開いたタブが端末内に残ります。アプリを削除すると一緒に消えます。'),
                    ('マップ', 'マップタブは Apple マップを使います。地図の表示に必要な通信には、Apple のプライバシーポリシーが適用されます。'),
                    ('ご意見の送信', 'アプリからご意見を送ると、その内容を受け取ります。返信用のお名前とメールアドレスは入力された場合にだけ受け取り、返信のためだけに使います。'),
                    ('変更について', 'このポリシーを変更するときは、まずこのページでお知らせします。', '施行日: 2026年12月30日')],
 },
 'zh-Hans': {
  'dir': 'zh-Hans/', 'name': '简体中文', 'app': '英国地铁指南',
  'tagline': '伦敦地铁，该坐开往哪里的车',
  'headline': '伦敦地铁，按显示屏上的终点站告诉你',
  'lead': '选好出发站和到达站，就告诉你该坐哪条线路，以及显示屏上会出现的终点站。',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': '请乘坐 Morden via Bank',
  'icon_alt': '英国地铁指南应用图标', 'nav_label': '页面', 'lang_label': '语言',
  'home': '首页', 'support': '支持', 'privacy': '隐私政策',
  'contact': f'有疑问或发现车站信息有误，请发邮件到 {MAIL}。',
  'credit_title': '数据来源',
  'unofficial': '本应用不是 Transport for London 的官方应用。',
  'features': [('和显示屏一模一样', '伦敦地铁的同一个站台会开来终点站不同的列车。能到你那一站的列车开往哪里，按显示屏上的英文原样显示。'),
               ('分叉的线路', '像 Northern line 这样中途分叉的线路，还会告诉你列车要经过哪一边。'),
               ('线路和地图', '地铁加上 DLR、Elizabeth line 和 Overground，共 19 条线路、428 个车站，按线路颜色在列表和地图上查看。'),
               ('没有网络也能用', '线路数据都在应用里，在地下也能查路线。')],
  'support_lead': '请先看看常见问题。',
  'faq': [('我该坐哪一趟车？', '选好出发站和到达站，就会告诉你该坐哪条线路，以及显示屏上会出现的终点站。像 Northern line 这样分叉的线路，还会注明是经 Bank 还是经 Charing Cross。'),
          ('“只开到以下车站的列车也可以坐”是什么意思？', '有些列车不开到终点，中途就结束。只要它经过你要下车的站，就可以坐。这样的终点站也会一并列出。'),
          ('时间和实际不一样', '用时是按站间距离估算的。实际时刻表和运行情况请以车站内的通知为准。'),
          ('能看票价吗？', '目前还没有。票价计划在之后的更新中加入。'),
          ('会提示施工或运行调整吗？', '不会。应用不提供实时运行信息。周末和夜间的运行可能有变化，请同时留意车站内的通知。'),
          ('没有网络能用吗？', '能。线路和车站数据都在应用里，查路线不需要联网。只有地图页的底图需要网络。'),
          ('车站或线路有误', '请在应用的“关于”页发送反馈，或者发邮件告诉我们，我们会在下次更新中修正。')],
  'privacy_desc': '英国地铁指南不收集个人信息。',
  'privacy_lead': '英国地铁指南没有账号、广告和跟踪，也不使用定位和相机。',
  'privacy_cards': [('定位和相机', '本应用不使用定位和相机，也不会请求这些权限。'),
                    ('留在设备上的内容', '最后一次选择的出发站和到达站，以及最后查看的标签页，会保存在设备上。删除应用时会一并删除。'),
                    ('地图', '地图页使用 Apple 地图。绘制地图所需的请求适用 Apple 的隐私政策。'),
                    ('发送反馈', '你在应用里发送反馈时，我们会收到你写的内容。用于回复的姓名和邮箱只有在你填写时才会收到，并且只用于回复。'),
                    ('政策变更', '本政策如有变更，会先在本页面公布。', '生效日期: 2026年12月30日')],
 },
 'zh-Hant': {
  'dir': 'zh-Hant/', 'name': '繁體中文', 'app': '英國地鐵指南',
  'tagline': '倫敦地鐵，該搭開往哪裡的車',
  'headline': '倫敦地鐵，照看板上的終點告訴你',
  'lead': '選好出發站和抵達站，就告訴你該搭哪條路線，以及看板上會出現的終點。',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': '請搭 Morden via Bank',
  'icon_alt': '英國地鐵指南 App 圖示', 'nav_label': '頁面', 'lang_label': '語言',
  'home': '首頁', 'support': '支援', 'privacy': '隱私權政策',
  'contact': f'有疑問或發現車站資訊有誤，請寄信到 {MAIL}。',
  'credit_title': '資料來源',
  'unofficial': '本 App 不是 Transport for London 的官方 App。',
  'features': [('和看板一模一樣', '倫敦地鐵的同一個月台會開來終點不同的列車。能到你那一站的列車開往哪裡，照看板上的英文原樣顯示。'),
               ('分岔的路線', '像 Northern line 這樣中途分岔的路線，還會告訴你列車要經過哪一邊。'),
               ('路線和地圖', '地鐵加上 DLR、Elizabeth line 和 Overground，共 19 條路線、428 個車站，依路線顏色在列表和地圖上查看。'),
               ('沒有網路也能用', '路線資料都在 App 裡，在地下也能查路線。')],
  'support_lead': '請先看看常見問題。',
  'faq': [('我該搭哪一班車？', '選好出發站和抵達站，就會告訴你該搭哪條路線，以及看板上會出現的終點。像 Northern line 這樣分岔的路線，還會註明是經 Bank 還是經 Charing Cross。'),
          ('「只開到這些站的列車也可以搭」是什麼意思？', '有些列車不開到終點，中途就結束。只要它會經過你要下車的站，就可以搭。這樣的終點也會一併列出。'),
          ('時間和實際不一樣', '所需時間是依站間距離估算的。實際時刻表和營運狀況請以車站內的公告為準。'),
          ('看得到票價嗎？', '目前還沒有。票價預計在之後的更新加入。'),
          ('會提醒施工或營運異動嗎？', '不會。App 不提供即時營運資訊。週末和夜間的營運可能有變動，請一併留意車站內的公告。'),
          ('沒有網路能用嗎？', '可以。路線和車站資料都在 App 裡，查路線不需要連線。只有地圖分頁的底圖需要網路。'),
          ('車站或路線有誤', '請在 App 的「關於」分頁傳送意見，或寄信告訴我們，我們會在下次更新修正。')],
  'privacy_desc': '英國地鐵指南不蒐集個人資料。',
  'privacy_lead': '英國地鐵指南沒有帳號、廣告和追蹤，也不使用定位和相機。',
  'privacy_cards': [('定位和相機', '本 App 不使用定位和相機，也不會要求這些權限。'),
                    ('留在裝置上的內容', '最後一次選擇的出發站和抵達站，以及最後查看的分頁，會留在裝置上。刪除 App 時會一併刪除。'),
                    ('地圖', '地圖分頁使用 Apple 地圖。繪製地圖所需的連線適用 Apple 的隱私權政策。'),
                    ('傳送意見', '你在 App 裡傳送意見時，我們會收到你寫的內容。回覆用的姓名和電子郵件只有在你填寫時才會收到，而且只用來回覆。'),
                    ('政策變更', '本政策如有變更，會先在本頁面公告。', '生效日期: 2026年12月30日')],
 },
 'es': {
  'dir': 'es/', 'name': 'Español', 'app': 'UK Transit',
  'tagline': 'El metro de Londres, por el destino del panel',
  'headline': 'Descubre qué tren de Londres es el tuyo',
  'lead': 'Elige dos estaciones y verás qué línea coger y qué destino aparece en el panel del andén.',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Coge el tren Morden via Bank',
  'icon_alt': 'Icono de la app UK Transit', 'nav_label': 'Páginas', 'lang_label': 'Idioma',
  'home': 'Inicio', 'support': 'Ayuda', 'privacy': 'Política de privacidad',
  'contact': f'¿Tienes dudas o has visto un dato incorrecto de una estación? Escribe a {MAIL}.',
  'credit_title': 'Fuentes de datos',
  'unofficial': 'Esta app no es una aplicación oficial de Transport for London.',
  'features': [('Igual que en el panel', 'En Londres, por un mismo andén pasan trenes con destinos distintos. La app muestra los destinos que llegan a tu parada, escritos como en el panel.'),
               ('Líneas que se bifurcan', 'Cuando una línea se divide, como la Northern line, la app también indica por qué ramal tiene que ir el tren.'),
               ('Líneas y mapa', 'Consulta 19 líneas y 428 estaciones con el color de cada línea, incluidos el DLR, la Elizabeth line y el Overground, en lista o en el mapa.'),
               ('Funciona sin conexión', 'Los datos de la red están guardados en la app, así que funciona bajo tierra.')],
  'support_lead': 'Consulta primero las preguntas frecuentes.',
  'faq': [('¿Qué tren tengo que coger?', 'Elige de dónde sales y adónde vas. La app muestra la línea que debes coger y el destino que aparece en el panel del andén. En las líneas que se dividen, como la Northern line, también indica si el tren debe ir via Bank o via Charing Cross.'),
          ('¿Qué significa «También te sirven los trenes que terminan en estas estaciones»?', 'Algunos trenes terminan antes del final de la línea. Si aun así pasan por tu parada, puedes subir. La app muestra también esos destinos.'),
          ('Los tiempos no coinciden con la realidad', 'Los tiempos son estimaciones según la distancia entre estaciones. Para los horarios reales y los cambios de servicio, sigue los avisos de la estación.'),
          ('¿Muestra las tarifas?', 'Todavía no. Está previsto añadir las tarifas en una actualización posterior.'),
          ('¿Avisa de cierres o cambios de servicio?', 'No. La app no tiene información del servicio en tiempo real. El servicio puede cambiar por la noche y los fines de semana, así que consulta también los avisos de la estación.'),
          ('¿Funciona sin conexión?', 'Sí. Las líneas y las estaciones están guardadas en la app, así que puedes buscar rutas sin conexión. Solo el mapa de fondo de la pestaña Mapa necesita internet.'),
          ('Una estación o una línea está mal', 'Envíanos tu opinión desde la pestaña Información de la app o escríbenos por correo, y lo corregiremos en la próxima actualización.')],
  'privacy_desc': 'UK Transit no recopila información personal.',
  'privacy_lead': 'UK Transit no tiene cuentas, anuncios ni seguimiento. Tampoco usa tu ubicación ni tu cámara.',
  'privacy_cards': [('Ubicación y cámara', 'Esta app no usa tu ubicación ni tu cámara, y nunca pide esos permisos.'),
                    ('Lo que se queda en tu dispositivo', 'Las últimas estaciones que elegiste y la última pestaña que viste se guardan en tu dispositivo. Al eliminar la app también se borran.'),
                    ('Mapas', 'La pestaña Mapa usa Apple Maps. Las solicitudes necesarias para dibujar el mapa se rigen por la política de privacidad de Apple.'),
                    ('Envío de opiniones', 'Cuando envías tu opinión desde la app, recibimos lo que has escrito. El nombre y el correo solo se reciben si los indicas, y se usan únicamente para responderte.'),
                    ('Cambios', 'Si esta política cambia, se avisará primero en esta página.', 'En vigor desde el 30 de diciembre de 2026')],
 },
 'fr': {
  'dir': 'fr/', 'name': 'Français', 'app': 'UK Transit',
  'tagline': 'Le métro de Londres, par la destination du panneau',
  'headline': 'Sachez quel train prendre à Londres',
  'lead': 'Choisissez deux stations et voyez la ligne à prendre et la destination affichée sur le panneau du quai.',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Prenez le train Morden via Bank',
  'icon_alt': 'Icône de l’app UK Transit', 'nav_label': 'Pages', 'lang_label': 'Langue',
  'home': 'Accueil', 'support': 'Assistance', 'privacy': 'Politique de confidentialité',
  'contact': f'Une question ou une erreur sur une station ? Écrivez à {MAIL}.',
  'credit_title': 'Sources des données',
  'unofficial': 'Cette app n’est pas une application officielle de Transport for London.',
  'features': [('Comme sur le panneau', 'À Londres, des trains aux destinations différentes passent sur le même quai. L’app affiche les destinations qui desservent votre station, écrites comme sur le panneau.'),
               ('Les lignes à branches', 'Quand une ligne se divise, comme la Northern line, l’app précise aussi par quelle branche le train doit passer.'),
               ('Lignes et plan', 'Parcourez 19 lignes et 428 stations aux couleurs de leur ligne, y compris le DLR, l’Elizabeth line et l’Overground, en liste ou sur le plan.'),
               ('Fonctionne hors ligne', 'Les données du réseau sont enregistrées dans l’app : elle fonctionne sous terre.')],
  'support_lead': 'Commencez par les questions fréquentes.',
  'faq': [('Quel train dois-je prendre ?', 'Choisissez vos stations de départ et d’arrivée. L’app indique la ligne à prendre et la destination affichée sur le panneau du quai. Sur les lignes qui se divisent, comme la Northern line, elle précise aussi si le train doit passer via Bank ou via Charing Cross.'),
          ('Que signifie « Les trains dont le terminus est l’une de ces stations conviennent aussi » ?', 'Certains trains s’arrêtent avant le bout de la ligne. S’ils passent quand même par votre station, vous pouvez les prendre. L’app affiche aussi ces destinations.'),
          ('Les durées ne correspondent pas à la réalité', 'Les durées sont des estimations calculées d’après la distance entre les stations. Pour les horaires réels et les changements de service, suivez les avis en station.'),
          ('L’app affiche-t-elle les tarifs ?', 'Pas encore. Les tarifs sont prévus dans une prochaine mise à jour.'),
          ('Signale-t-elle les fermetures ou les changements de service ?', 'Non. L’app ne propose pas d’info trafic en temps réel. Le service peut changer la nuit et le week-end : consultez aussi les avis en station.'),
          ('Fonctionne-t-elle hors ligne ?', 'Oui. Les lignes et les stations sont enregistrées dans l’app : la recherche d’itinéraire fonctionne sans connexion. Seul le fond de carte de l’onglet Plan a besoin d’internet.'),
          ('Une station ou une ligne est fausse', 'Envoyez-nous un commentaire depuis l’onglet À propos de l’app, ou écrivez-nous par e-mail : ce sera corrigé dans la prochaine mise à jour.')],
  'privacy_desc': 'UK Transit ne collecte aucune donnée personnelle.',
  'privacy_lead': 'UK Transit n’a ni compte, ni publicité, ni suivi. L’app n’utilise ni votre position ni votre appareil photo.',
  'privacy_cards': [('Position et appareil photo', 'Cette app n’utilise ni votre position ni votre appareil photo, et ne demande jamais ces autorisations.'),
                    ('Ce qui reste sur votre appareil', 'Les dernières stations choisies et le dernier onglet consulté restent sur votre appareil. Ils sont effacés quand vous supprimez l’app.'),
                    ('Plans', 'L’onglet Plan utilise Apple Plans. Les requêtes nécessaires à l’affichage du plan relèvent de la politique de confidentialité d’Apple.'),
                    ('Envoi de commentaires', 'Quand vous envoyez un commentaire depuis l’app, nous recevons ce que vous avez écrit. Un nom et une adresse e-mail ne sont reçus que si vous les saisissez, et ne servent qu’à vous répondre.'),
                    ('Modifications', 'Si cette politique change, cette page est mise à jour en premier.', 'En vigueur depuis le 30 décembre 2026')],
 },
 'de': {
  'dir': 'de/', 'name': 'Deutsch', 'app': 'UK Transit',
  'tagline': 'Londoner U-Bahn, nach dem Fahrtziel auf der Anzeige',
  'headline': 'Wissen, welcher Zug in London deiner ist',
  'lead': 'Wähle zwei Stationen und sieh, welche Linie du nimmst und welches Fahrtziel auf der Anzeige am Bahnsteig steht.',
  'sign_eyebrow': 'NORTHERN LINE',
  'sign_big': 'Nimm den Zug Morden via Bank',
  'icon_alt': 'App-Symbol von UK Transit', 'nav_label': 'Seiten', 'lang_label': 'Sprache',
  'home': 'Start', 'support': 'Hilfe', 'privacy': 'Datenschutzerklärung',
  'contact': f'Fragen oder eine falsche Stationsangabe entdeckt? Schreib an {MAIL}.',
  'credit_title': 'Datenquellen',
  'unofficial': 'Diese App ist keine offizielle App von Transport for London.',
  'features': [('Wie auf der Anzeige', 'In London fahren am selben Bahnsteig Züge mit verschiedenen Zielen. Die App zeigt die Fahrtziele, die an deiner Station halten, im Wortlaut der Anzeige.'),
               ('Linien, die sich verzweigen', 'Wo sich eine Linie teilt, etwa die Northern line, sagt dir die App auch, über welchen Ast der Zug fahren muss.'),
               ('Linien und Karte', 'Sieh dir 19 Linien und 428 Stationen in ihren Linienfarben an, einschließlich DLR, Elizabeth line und Overground, als Liste oder auf der Karte.'),
               ('Funktioniert offline', 'Die Netzdaten sind in der App gespeichert, sie funktioniert also auch im Tunnel.')],
  'support_lead': 'Sieh dir zuerst die häufigen Fragen an.',
  'faq': [('Welchen Zug muss ich nehmen?', 'Wähle Start und Ziel. Die App zeigt die Linie, die du nimmst, und das Fahrtziel auf der Anzeige am Bahnsteig. Bei Linien, die sich teilen, etwa der Northern line, sagt sie auch, ob der Zug via Bank oder via Charing Cross fahren muss.'),
          ('Was bedeutet „Züge, die an diesen Stationen enden, passen auch“?', 'Manche Züge enden vor der Endstation der Linie. Wenn sie trotzdem an deiner Station halten, kannst du einsteigen. Die App nennt auch diese Fahrtziele.'),
          ('Die Zeiten stimmen nicht mit der Wirklichkeit überein', 'Fahrzeiten sind Schätzungen anhand der Entfernung zwischen den Stationen. Für echte Fahrpläne und Änderungen im Betrieb gelten die Aushänge in der Station.'),
          ('Zeigt die App Fahrpreise?', 'Noch nicht. Fahrpreise sind für ein späteres Update geplant.'),
          ('Kennt die App Sperrungen oder Änderungen im Betrieb?', 'Nein. Die App hat keine Betriebsinfos in Echtzeit. Nachts und am Wochenende kann sich der Betrieb ändern, achte deshalb auch auf die Aushänge in der Station.'),
          ('Funktioniert die App offline?', 'Ja. Linien und Stationen sind in der App gespeichert, die Routensuche klappt also ohne Verbindung. Nur die Hintergrundkarte im Tab Karte braucht Internet.'),
          ('Eine Station oder Linie ist falsch', 'Schick uns Feedback über den Tab Info in der App oder schreib uns eine E-Mail, dann wird es im nächsten Update korrigiert.')],
  'privacy_desc': 'UK Transit erhebt keine personenbezogenen Daten.',
  'privacy_lead': 'UK Transit hat keine Konten, keine Werbung und kein Tracking. Die App nutzt weder deinen Standort noch deine Kamera.',
  'privacy_cards': [('Standort und Kamera', 'Diese App nutzt weder deinen Standort noch deine Kamera und fragt nie nach diesen Berechtigungen.'),
                    ('Was auf deinem Gerät bleibt', 'Die zuletzt gewählten Stationen und der zuletzt geöffnete Tab bleiben auf deinem Gerät. Wenn du die App löschst, werden sie mit entfernt.'),
                    ('Karten', 'Der Tab Karte nutzt Apple Karten. Für Anfragen, die zum Zeichnen der Karte nötig sind, gilt die Datenschutzrichtlinie von Apple.'),
                    ('Feedback senden', 'Wenn du aus der App Feedback sendest, erhalten wir, was du geschrieben hast. Name und E-Mail-Adresse erhalten wir nur, wenn du sie angibst, und nutzen sie nur für die Antwort.'),
                    ('Änderungen', 'Wenn sich diese Erklärung ändert, wird zuerst diese Seite aktualisiert.', 'Gültig ab 30. Dezember 2026')],
 },
}

BASE = f"https://m1zz.github.io/{REPO}/"
SCRIPTS = Path(__file__).resolve().parent
DOCS = SCRIPTS.parent / "docs"
SEP = " · "


def url(lang, name):
    return BASE + TEXT[lang]["dir"] + ("" if name == "index.html" else name)


def page(lang, name, title, description, body):
    T = TEXT[lang]
    up = "../" if T["dir"] else ""
    pages = {"index.html": T["home"], "support.html": T["support"], "privacy.html": T["privacy"]}
    nav = "\n".join(
        f'    <a href="{n}"' + (' aria-current="page"' if n == name else "") + f">{label}</a>"
        for n, label in pages.items()
    )
    alternates = "\n".join(f'<link rel="alternate" hreflang="{code}" href="{url(code, name)}">' for code in TEXT)
    switch = SEP.join(
        f'<a href="{up}{TEXT[code]["dir"]}{name}" hreflang="{code}" lang="{code}"'
        + (' aria-current="page"' if code == lang else "") + f'>{TEXT[code]["name"]}</a>'
        for code in TEXT
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{url(lang, name)}">
{alternates}
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}icon.png">
<link rel="apple-touch-icon" href="{up}icon.png">
</head>
<body>
<div class="container">

  <header class="site">
    <img src="{up}icon.png" alt="{T["icon_alt"]}">
    <div>
      <div class="title">{T["app"]}</div>
      <div class="subtitle">{T["tagline"]}</div>
    </div>
  </header>

  <nav class="pages" aria-label="{T["nav_label"]}">
{nav}
  </nav>

  <main>
{body}
    <div class="contact">
      {T["contact"]}
    </div>
  </main>

  <footer class="site">
    © 2026 Leeo · <a href="support.html">{T["support"]}</a> · <a href="privacy.html">{T["privacy"]}</a>
    <nav aria-label="{T["lang_label"]}">{switch}</nav>
  </footer>
</div>
</body>
</html>
"""


def card(title, *paras):
    return '    <div class="card">\n      <h3>' + title + "</h3>\n" + "".join(f"      <p>{p}</p>\n" for p in paras) + "    </div>\n"


def home(T):
    out = f'    <h1>{T["headline"]}</h1>\n    <p class="lead">{T["lead"]}</p>\n'
    out += f'    <div class="sign"><div class="eyebrow">{T["sign_eyebrow"]}</div><div class="big">{T["sign_big"]}</div></div>\n'
    out += "".join(card(*c) for c in T["features"])
    out += f'    <h2>{T["credit_title"]}</h2>\n    <div class="card"><p>{CREDIT} {T["unofficial"]}</p></div>\n'
    return out


def support(T):
    out = f'    <h1>{T["support"]}</h1>\n    <p class="lead">{T["support_lead"]}</p>\n'
    return out + "".join(card(*c) for c in T["faq"])


def privacy(lang, T):
    kit = (SCRIPTS / f"privacy-kit.{lang}.html").read_text(encoding="utf-8")
    out = f'    <h1>{T["privacy"]}</h1>\n    <p class="lead">{T["privacy_lead"]}</p>\n'
    out += f'    <div class="card">{kit}</div>\n'
    return out + "".join(card(*c) for c in T["privacy_cards"])


def main():
    for lang, T in TEXT.items():
        d = DOCS / T["dir"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(lang, "index.html", T["app"] + SEP + T["tagline"], T["lead"], home(T)), encoding="utf-8")
        (d / "support.html").write_text(page(lang, "support.html", T["support"] + SEP + T["app"], T["lead"], support(T)), encoding="utf-8")
        (d / "privacy.html").write_text(page(lang, "privacy.html", T["privacy"] + SEP + T["app"], T["privacy_desc"], privacy(lang, T)), encoding="utf-8")
    print("docs 를 만들었습니다:", DOCS, "·", ", ".join(TEXT))


if __name__ == "__main__":
    main()
