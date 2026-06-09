"""
Local Knowledge Base Service

This service provides information about local plants, attractions, and regional
features with location-based customization for hospitality use cases.
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class KnowledgeCategory(Enum):
    """Categories of local knowledge"""
    PLANTS = "plants"
    ATTRACTIONS = "attractions"
    WILDLIFE = "wildlife"
    CULTURE = "culture"
    CUISINE = "cuisine"
    ACTIVITIES = "activities"


@dataclass
class KnowledgeItem:
    """Item in the knowledge base"""
    item_id: str
    name: str
    category: KnowledgeCategory
    description: str
    location: str
    local_name: Optional[str] = None
    seasonal_info: Optional[str] = None
    cultural_significance: Optional[str] = None
    practical_info: Optional[str] = None


@dataclass
class QueryResult:
    """Result of a knowledge base query"""
    items: List[KnowledgeItem]
    query: str
    location: str
    total_results: int


class LocalKnowledgeService:
    """
    Service for local knowledge base queries
    
    Provides:
    - Information about local plants and flora
    - Details about regional attractions
    - Location-based content customization
    - Promotional content generation with local highlights
    """
    
    def __init__(self):
        """Initialize local knowledge service"""
        self.knowledge_base = self._initialize_knowledge_base()
        self.location_index = self._build_location_index()

    
    def query_plants(self, query: str, location: str) -> QueryResult:
        """Query information about local plants"""
        return self._query_by_category(query, location, KnowledgeCategory.PLANTS)
    
    def query_attractions(self, query: str, location: str) -> QueryResult:
        """Query information about local attractions"""
        return self._query_by_category(query, location, KnowledgeCategory.ATTRACTIONS)
    
    def query_wildlife(self, query: str, location: str) -> QueryResult:
        """Query information about local wildlife"""
        return self._query_by_category(query, location, KnowledgeCategory.WILDLIFE)
    
    def get_location_highlights(self, location: str, limit: int = 5) -> List[KnowledgeItem]:
        """Get top highlights for a location"""
        location_items = self.location_index.get(location.lower(), [])
        priority_categories = [KnowledgeCategory.ATTRACTIONS, KnowledgeCategory.CULTURE, KnowledgeCategory.ACTIVITIES]
        highlights = []
        for item_id in location_items:
            if len(highlights) >= limit:
                break
            item = self.knowledge_base.get(item_id)
            if item and item.category in priority_categories:
                highlights.append(item)
        for item_id in location_items:
            if len(highlights) >= limit:
                break
            item = self.knowledge_base.get(item_id)
            if item and item not in highlights:
                highlights.append(item)
        return highlights[:limit]
    
    def generate_promotional_content(self, location: str, property_name: str, target_audience: str = "general") -> str:
        """Generate promotional content highlighting local features"""
        highlights = self.get_location_highlights(location, limit=3)
        if not highlights:
            return f"Welcome to {property_name} in {location}. Experience the beauty and culture of this unique destination."
        intro = f"Discover {location} at {property_name}\n\n"
        features = []
        for item in highlights:
            if item.category == KnowledgeCategory.ATTRACTIONS:
                features.append(f"• Visit {item.name}: {item.description}")
            elif item.category == KnowledgeCategory.PLANTS:
                features.append(f"• Explore {item.name}: {item.description}")
            elif item.category == KnowledgeCategory.CULTURE:
                features.append(f"• Experience {item.name}: {item.description}")
            else:
                features.append(f"• Enjoy {item.name}: {item.description}")
        content = intro + "\n".join(features)
        content += f"\n\nBook your stay at {property_name} and immerse yourself in the local experience."
        return content
    
    def get_detailed_information(self, item_id: str) -> Optional[KnowledgeItem]:
        """Get detailed information about a specific item"""
        return self.knowledge_base.get(item_id)
    
    def search_by_name(self, name: str, location: Optional[str] = None) -> List[KnowledgeItem]:
        """Search knowledge base by name"""
        results = []
        name_lower = name.lower()
        for item in self.knowledge_base.values():
            name_match = name_lower in item.name.lower() or (item.local_name and name_lower in item.local_name.lower())
            location_match = location is None or location.lower() in item.location.lower()
            if name_match and location_match:
                results.append(item)
        return results
    
    def _query_by_category(self, query: str, location: str, category: KnowledgeCategory) -> QueryResult:
        """Query knowledge base by category"""
        query_lower = query.lower()
        location_lower = location.lower()
        matching_items = []
        for item in self.knowledge_base.values():
            if item.category != category:
                continue
            if location_lower not in item.location.lower():
                continue
            if (query_lower in item.name.lower() or query_lower in item.description.lower() or 
                (item.local_name and query_lower in item.local_name.lower())):
                matching_items.append(item)
        return QueryResult(items=matching_items, query=query, location=location, total_results=len(matching_items))

    
    def _initialize_knowledge_base(self) -> Dict[str, KnowledgeItem]:
        """Initialize knowledge base with sample data"""
        items = [
            KnowledgeItem(item_id="plant_001", name="Saffron Crocus", category=KnowledgeCategory.PLANTS,
                description="The precious saffron flower that blooms in autumn, producing the world's most expensive spice",
                location="Kashmir", local_name="Kong", seasonal_info="Blooms in October-November",
                cultural_significance="Kashmir's golden treasure, cultivated for centuries",
                practical_info="Best viewed in Pampore saffron fields"),
            KnowledgeItem(item_id="plant_002", name="Chinar Tree", category=KnowledgeCategory.PLANTS,
                description="Majestic maple tree with large leaves that turn brilliant red in autumn",
                location="Kashmir", local_name="Bouin", seasonal_info="Most beautiful in autumn (September-November)",
                cultural_significance="Symbol of Kashmir, planted by Mughal emperors",
                practical_info="Found throughout Dal Lake and Mughal gardens"),
            KnowledgeItem(item_id="attr_001", name="Dal Lake", category=KnowledgeCategory.ATTRACTIONS,
                description="Iconic lake with houseboats, shikaras, and floating gardens",
                location="Kashmir", local_name="Dal", seasonal_info="Beautiful year-round, frozen in winter",
                cultural_significance="Heart of Srinagar, featured in countless Bollywood films",
                practical_info="Shikara rides available, stay in traditional houseboats"),
            KnowledgeItem(item_id="attr_002", name="Gulmarg", category=KnowledgeCategory.ATTRACTIONS,
                description="Meadow of flowers and premier ski resort with world's highest gondola",
                location="Kashmir", local_name="Gulmarg", seasonal_info="Skiing in winter, trekking in summer",
                cultural_significance="Historic meadow, now adventure sports hub",
                practical_info="Gondola ride to Apharwat Peak, skiing December-March"),
            KnowledgeItem(item_id="plant_003", name="Khejri Tree", category=KnowledgeCategory.PLANTS,
                description="Desert tree sacred to Bishnoi community, provides shade and fodder",
                location="Rajasthan", local_name="Khejri", seasonal_info="Evergreen, flowers in spring",
                cultural_significance="363 Bishnois sacrificed lives to protect these trees in 1730",
                practical_info="Common in Thar Desert, provides valuable timber and food"),
            KnowledgeItem(item_id="attr_003", name="Amber Fort", category=KnowledgeCategory.ATTRACTIONS,
                description="Magnificent hilltop fort with stunning architecture and mirror palace",
                location="Jaipur", local_name="Amer Qila", seasonal_info="Best visited October-March",
                cultural_significance="Built by Raja Man Singh I in 1592, UNESCO World Heritage Site",
                practical_info="Elephant rides available, sound and light show in evening"),
            KnowledgeItem(item_id="cult_001", name="Kathakali Dance", category=KnowledgeCategory.CULTURE,
                description="Classical dance-drama with elaborate costumes and makeup",
                location="Kerala", local_name="Kathakali",
                cultural_significance="Ancient art form depicting Hindu epics",
                practical_info="Performances available at cultural centers, makeup process takes 3-4 hours"),
            KnowledgeItem(item_id="cuis_001", name="Kerala Sadya", category=KnowledgeCategory.CUISINE,
                description="Traditional vegetarian feast served on banana leaf with 24+ dishes",
                location="Kerala", local_name="Sadya", seasonal_info="Special during Onam festival (August-September)",
                cultural_significance="Served at weddings and festivals, represents Kerala's culinary heritage",
                practical_info="Eaten with hands, specific order of dishes")
        ]
        return {item.item_id: item for item in items}
    
    def _build_location_index(self) -> Dict[str, List[str]]:
        """Build index of items by location"""
        index = {}
        for item_id, item in self.knowledge_base.items():
            location_key = item.location.lower()
            if location_key not in index:
                index[location_key] = []
            index[location_key].append(item_id)
        return index
    
    def get_all_locations(self) -> List[str]:
        """Get list of all locations in knowledge base"""
        return list(self.location_index.keys())
    
    def get_categories(self) -> List[str]:
        """Get list of all knowledge categories"""
        return [cat.value for cat in KnowledgeCategory]
