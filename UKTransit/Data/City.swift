import MapKit
import SwiftUI

/// 이 앱이 다루는 도시. 화면 코드는 길찾기 시리즈가 같고 여기만 다르다.
enum City {
    struct Fear {
        let symbol: String
        let text: LocalizedStringKey
    }

    /// 역 이름을 몰라도 고를 수 있는 곳: 공항과 여행자가 많이 가는 곳. `id` 는 내릴 역.
    struct Place {
        let id: String
        let symbol: String
        let name: LocalizedStringResource
    }

    /// 처음 타는 사람 안내의 한 단계.
    struct GuideStep {
        let symbol: String
        let title: LocalizedStringKey
        let text: LocalizedStringKey
    }

    static let appName: LocalizedStringKey = "영국길찾기"
    static let fearsTitle: LocalizedStringKey = "런던에서 헷갈리는 것"
    /// 이 도시에서 처음 타는 사람이 무서워하는 것 (조사로 확인하기 전의 가정). 앱이 하나씩 답해야 할 목록이다.
    static let fears: [Fear] = [
        Fear(symbol: "arrow.triangle.branch", text: "같은 승강장에 행선지가 다른 열차가 와요"),
        Fear(symbol: "sterlingsign.circle", text: "구역과 시간대에 따라 요금이 달라요"),
        Fear(symbol: "point.topleft.down.to.point.bottomright.curvepath", text: "노선이 갈라져 내 역에 안 가는 열차가 있어요"),
        Fear(symbol: "creditcard.trianglebadge.exclamationmark", text: "나갈 때 카드를 안 찍으면 요금을 더 내요"),
    ]
    static let guideTitle: LocalizedStringKey = "런던 지하철 처음 타기"
    /// 이 나라에 처음 온 사람이 타기 전에 알아야 하는 것. 요금처럼 자주 바뀌는 숫자는 적지 않는다.
    static let guide: [GuideStep] = [
        GuideStep(symbol: "creditcard", title: "표를 따로 사지 않아도 돼요",
                  text: "비접촉 결제가 되는 카드나 휴대폰을 개찰구의 노란 판에 대면 들어갑니다. 해외에서 만든 카드도 많이 되지만, 안 되는 카드도 있습니다."),
        GuideStep(symbol: "arrow.left.arrow.right", title: "들어갈 때와 나갈 때 같은 것으로 찍어요",
                  text: "나갈 때도 같은 카드나 같은 기기를 대야 맞는 요금이 나옵니다. 카드와 휴대폰을 섞어 쓰면 따로 계산됩니다."),
        GuideStep(symbol: "safari", title: "승강장은 방향으로 나뉘어요",
                  text: "Northbound 는 북쪽, Southbound 는 남쪽, Eastbound 는 동쪽, Westbound 는 서쪽으로 가는 승강장입니다. 승강장 입구의 역 목록에 내릴 역이 있는지 보세요."),
        GuideStep(symbol: "arrow.triangle.branch", title: "전광판의 행선지를 보고 타요",
                  text: "같은 승강장에 행선지가 다른 열차가 옵니다. 이 앱이 알려 주는 행선지와 전광판의 행선지가 같은지 맞춰 보세요."),
        GuideStep(symbol: "figure.stand", title: "에스컬레이터는 오른쪽에 서요",
                  text: "왼쪽은 걸어가는 사람을 위해 비워 둡니다."),
        GuideStep(symbol: "rectangle.portrait.and.arrow.right", title: "Way out 이 나가는 길이에요",
                  text: "갈아탈 때는 노선 이름과 색이 적힌 표지판을 따라가세요."),
    ]
    static let places: [Place] = [
        Place(id: "910GHTRWAPT", symbol: "airplane", name: "히스로 공항 2, 3 터미널"),
        Place(id: "910GHTRWTM4", symbol: "airplane", name: "히스로 공항 4 터미널"),
        Place(id: "910GHTRWTM5", symbol: "airplane", name: "히스로 공항 5 터미널"),
        Place(id: "940GZZDLLCA", symbol: "airplane", name: "런던 시티 공항"),
        Place(id: "940GZZLUKSX", symbol: "train.side.front.car", name: "유로스타 타는 곳 (세인트 판크라스)"),
        Place(id: "940GZZLUWSM", symbol: "building.columns", name: "빅벤, 웨스트민스터 사원"),
        Place(id: "940GZZLUTWH", symbol: "building.columns", name: "런던 탑, 타워 브리지"),
        Place(id: "940GZZLUTCR", symbol: "building.columns", name: "대영박물관"),
        Place(id: "940GZZLUSKS", symbol: "building.columns", name: "자연사박물관, V&A 박물관"),
        Place(id: "940GZZLUCGN", symbol: "bag", name: "코번트 가든"),
        Place(id: "940GZZLUCTN", symbol: "bag", name: "캠든 마켓"),
        Place(id: "940GZZDLCUT", symbol: "sailboat", name: "그리니치"),
    ]
    /// 자료를 쓰는 조건으로 보여야 하는 출처 표시.
    static let credit = "Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019]. This app is not an official Transport for London app."
    static let region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 51.5074, longitude: -0.1278),
        span: MKCoordinateSpan(latitudeDelta: 0.35, longitudeDelta: 0.35))
}
