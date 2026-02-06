import json
from typing import List, Dict, Optional

# Mock Data for Taiwan EV Charging Stations
# In a real scenario, this would be fetched from data.gov.tw or MOEA API
MOCK_DB = [
    {
        "id": "TP001",
        "name": "Taipei 101 Charging Station",
        "city": "Taipei City",
        "district": "Xinyi District",
        "address": "No. 7, Section 5, Xinyi Rd, Xinyi District, Taipei City",
        "connectors": ["J1772", "Tesla"],
        "price": "Free for first hour, then 30 TWD/hr",
        "open_hours": "11:00 - 21:30"
    },
    {
        "id": "TP002",
        "name": "Daan Park Underground Parking",
        "city": "Taipei City",
        "district": "Daan District",
        "address": "No. 2, Section 2, Jianguo S Rd, Daan District, Taipei City",
        "connectors": ["J1772"],
        "price": "20 TWD/hr",
        "open_hours": "24H"
    },
    {
        "id": "TP003",
        "name": "Nangang Exhibition Center Hall 1",
        "city": "Taipei City",
        "district": "Nangang District",
        "address": "No. 1, Jingmao 2nd Rd, Nangang District, Taipei City",
        "connectors": ["J1772", "CCS1"],
        "price": "40 TWD/hr",
        "open_hours": "24H"
    },
    {
        "id": "NTP001",
        "name": "Banqiao Station Parking",
        "city": "New Taipei City",
        "district": "Banqiao District",
        "address": "No. 7, Section 2, Xianmin Blvd, Banqiao District, New Taipei City",
        "connectors": ["J1772", "Tesla"],
        "price": "30 TWD/hr",
        "open_hours": "24H"
    },
    {
        "id": "TC001",
        "name": "Taichung City Hall",
        "city": "Taichung City",
        "district": "Xitun District",
        "address": "No. 99, Section 3, Taiwan Blvd, Xitun District, Taichung City",
        "connectors": ["J1772", "CCS1", "CCS2"],
        "price": "Free",
        "open_hours": "08:00 - 18:00"
    },
    {
        "id": "TC002",
        "name": "National Museum of Natural Science",
        "city": "Taichung City",
        "district": "North District",
        "address": "No. 1, Guanqian Rd, North District, Taichung City",
        "connectors": ["J1772"],
        "price": "20 TWD/hr",
        "open_hours": "24H"
    },
    {
        "id": "KH001",
        "name": "Kaohsiung Main Station",
        "city": "Kaohsiung City",
        "district": "Sanmin District",
        "address": "No. 318, Jianguo 2nd Rd, Sanmin District, Kaohsiung City",
        "connectors": ["J1772", "Tesla"],
        "price": "30 TWD/hr",
        "open_hours": "24H"
    },
    {
        "id": "KH002",
        "name": "Pier-2 Art Center",
        "city": "Kaohsiung City",
        "district": "Yancheng District",
        "address": "No. 1, Dayi St, Yancheng District, Kaohsiung City",
        "connectors": ["J1772"],
        "price": "20 TWD/hr",
        "open_hours": "24H"
    }
]

def search_stations(city: str, district: Optional[str] = None) -> List[Dict]:
    """
    Search for EV charging stations in a specific city and optional district.
    
    Args:
        city: The city name (e.g., "Taipei City", "Taichung City").
        district: (Optional) The district name (e.g., "Xinyi District").
        
    Returns:
        A list of matching station dictionaries.
    """
    results = []
    # Normalize input for case-insensitive matching
    city_norm = city.lower().replace("taiwan", "").strip()
    
    for station in MOCK_DB:
        # Simple fuzzy match for city
        if city_norm in station["city"].lower():
            if district:
                if district.lower() in station["district"].lower():
                    results.append(station)
            else:
                results.append(station)
                
    return results

def get_station_details(station_id: str) -> Dict:
    """
    Get detailed information for a specific charging station by ID.
    
    Args:
        station_id: The unique ID of the station (e.g., "TP001").
        
    Returns:
        The station dictionary, or an error message if not found.
    """
    for station in MOCK_DB:
        if station["id"] == station_id:
            return station
    return {"error": "Station not found"}

def filter_by_connector(connector_type: str, city: Optional[str] = None) -> List[Dict]:
    """
    Filter stations by connector type (J1772, CCS1, CCS2, Tesla).
    
    Args:
        connector_type: The type of connector to look for.
        city: (Optional) Limit search to a specific city.
        
    Returns:
        List of matching stations.
    """
    results = []
    c_type_norm = connector_type.lower()
    
    for station in MOCK_DB:
        # Check if city matches (if provided)
        if city and city.lower() not in station["city"].lower():
            continue
            
        # Check connectors
        station_connectors = [c.lower() for c in station["connectors"]]
        if any(c_type_norm in sc for sc in station_connectors):
            results.append(station)
            
    return results
