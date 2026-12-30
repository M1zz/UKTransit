import XCTest
@testable import UKTransit

/// 길찾기가 지켜야 하는 것: 찾은 길은 실제로 이어져 있고, 탈 열차의 행선지를 말한다.
final class RoutePlannerTests: XCTestCase {
    private let network = Network.shared
    private lazy var planner = RoutePlanner(network: network)

    func testEveryStopIsAKnownStation() {
        XCTAssertFalse(network.lines.isEmpty)
        for line in network.lines {
            XCTAssertFalse(line.patterns.isEmpty, line.id)
            for pattern in line.patterns {
                XCTAssertGreaterThan(pattern.stops.count, 1, line.id)
                for id in pattern.stops { XCTAssertNotNil(network.station(id), "\(line.id) \(id)") }
            }
        }
        for station in network.stations { XCTAssertFalse(network.lines(at: station).isEmpty, station.name) }
    }

    /// 공항과 가 볼 곳은 모두 실제 역이어야 고를 수 있다.
    func testPlacesAreKnownStations() {
        XCTAssertFalse(City.places.isEmpty)
        XCTAssertEqual(Set(City.places.map(\.id)).count, City.places.count)
        for place in City.places { XCTAssertNotNil(network.station(place.id), place.id) }
        XCTAssertEqual(Set(City.guide.map(\.symbol)).count, City.guide.count)
    }

    /// 읽는 소리 자료는 언어마다 모든 역을 담고, 중국어는 간체와 번체를 가려 고른다.
    func testReadingsCoverEveryStation() {
        let bundle = Bundle(for: Network.self)
        for language in ["ko", "ja", "zh-Hans", "zh-Hant-TW"] {
            let readings = Network.readings(in: bundle, languages: [language])
            for station in network.stations { XCTAssertFalse((readings[station.id] ?? "").isEmpty, "\(language) \(station.name)") }
        }
        XCTAssertNotEqual(Network.readings(in: bundle, languages: ["zh-Hans"]), Network.readings(in: bundle, languages: ["zh-Hant"]))
    }

    func testKnownTripIsFound() throws {
        let from = try XCTUnwrap(network.station("910GHTRWTM5")), to = try XCTUnwrap(network.station("940GZZLUBNK"))
        let routes = planner.routes(from: from, to: to)
        XCTAssertFalse(routes.isEmpty)
        XCTAssertEqual(routes.first?.minutes, routes.map(\.minutes).min())
        XCTAssertTrue(planner.routes(from: from, to: from).isEmpty)
    }

    /// 역을 고르게 뽑아 길을 찾고, 길마다 끊긴 데가 없는지 본다.
    func testRoutesAreConnected() {
        let stations = network.stations
        let step = max(1, stations.count / 12)
        let sample = stride(from: 0, to: stations.count, by: step).map { stations[$0] }
        var found = 0
        for from in sample {
            for to in sample where from.group != to.group {
                let routes = planner.routes(from: from, to: to)
                XCTAssertEqual(Set(routes.map(\.id)).count, routes.count, "같은 길이 두 번 나온다: \(from.name) → \(to.name)")
                for route in routes {
                    found += 1
                    let label = "\(from.name) → \(to.name)"
                    XCTAssertEqual(route.rides.first?.boarding.group, from.group, label)
                    XCTAssertEqual(route.rides.last?.alighting.group, to.group, label)
                    for (a, b) in zip(route.rides, route.rides.dropFirst()) {
                        XCTAssertEqual(a.alighting.group, b.boarding.group, label)
                    }
                    for ride in route.rides {
                        XCTAssertFalse(ride.towards.isEmpty, label)
                        XCTAssertGreaterThan(ride.stops.count, 1, label)
                        XCTAssertTrue(runs(ride), "\(label): \(ride.line.id)")
                    }
                }
            }
        }
        XCTAssertGreaterThan(found, sample.count)
    }

    /// 실제 전광판 사진에서 읽은 행선지로 (위키미디어 공용):
    /// File:EarlsCourtTube_TrainIndicators.jpg, File:London_underground_destinations.jpg
    func testRealBoardDestinations() throws {
        // District: Earl's Court → Westminster. 전광판에는 끝까지 안 가는 열차가 더 많이 뜬다
        let east = try ride("940GZZLUECT", "940GZZLUWSM", line: "district")
        XCTAssertEqual(east.towards, ["Upminster"])
        for sign in ["TOWER HILL", "MANSION HOUSE", "PLAISTOW", "DAGENHAM EAST", "BARKING", "UPMINSTER"] {
            XCTAssertTrue(east.takes(sign: sign), sign)
        }
        for sign in ["WIMBLEDON", "RICHMOND", "EALING BROADWAY", "HIGH STREET KENSINGTON"] {
            XCTAssertFalse(east.takes(sign: sign), sign)
        }
        // Northern: 같은 Morden 행이라도 Bank 를 안 지나는 열차가 있다
        let south = try ride("940GZZLUCTN", "940GZZLUBNK", line: "northern")
        XCTAssertEqual(south.towards, ["Morden via Bank"])
        XCTAssertTrue(south.takes(sign: "Morden via Bank"))
        XCTAssertFalse(south.takes(sign: "Morden via Charing Cross"))
        // 북쪽으로: "1 Edgware via Bank 1 min", "2 High Barnet via Charing Cross 5 mins"
        let north = try ride("940GZZLUCPC", "940GZZLUCHX", line: "northern")
        XCTAssertTrue(north.takes(sign: "High Barnet via Charing Cross"))
        XCTAssertFalse(north.takes(sign: "Edgware via Bank"))
    }
    /// 옆 역에서 타거나 내리는 길은 걷는다고 말한다.
    func testChosenStationsAreKeptOrExplained() throws {
        let hub = try XCTUnwrap(network.station(City.places[0].id))
        for from in network.stations where from.group != hub.group && !network.linked(to: from).isEmpty {
            for (a, b) in [(from, hub), (hub, from)] {
                for route in planner.routes(from: a, to: b) {
                    XCTAssertEqual(route.from, a)
                    XCTAssertEqual(route.to, b)
                    XCTAssertEqual(route.walkToBoard == nil, route.rides[0].boarding == a, a.name)
                    XCTAssertEqual(route.walksAtEnd, route.rides[route.rides.count - 1].alighting != b, b.name)
                }
            }
        }
    }

    /// 이 노선을 한 번 타고 가는 구간.
    private func ride(_ from: String, _ to: String, line: String) throws -> Ride {
        let a = try XCTUnwrap(network.station(from)), b = try XCTUnwrap(network.station(to))
        return try XCTUnwrap(planner.ride(on: line, from: a, to: b))
    }

    /// 탄 구간이 그 노선의 한 갈래 위에 순서대로 놓여 있는가.
    private func runs(_ ride: Ride) -> Bool {
        let ids = ride.stops.map(\.id)
        return ride.line.patterns.contains { pattern in
            [pattern.stops, pattern.stops.reversed()].contains { stops in
                guard let start = stops.firstIndex(of: ids[0]), start + ids.count <= stops.count else { return false }
                return Array(stops[start..<start + ids.count]) == ids
            }
        }
    }
}
