import MapKit
import SwiftUI

/// 이 앱이 다루는 도시. 화면 코드는 길찾기 시리즈가 같고 여기만 다르다.
enum City {
    struct Fear {
        let symbol: String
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
    /// 자료를 쓰는 조건으로 보여야 하는 출처 표시.
    static let credit = "Powered by TfL Open Data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019]. This app is not an official Transport for London app."
    static let region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 51.5074, longitude: -0.1278),
        span: MKCoordinateSpan(latitudeDelta: 0.35, longitudeDelta: 0.35))
}
