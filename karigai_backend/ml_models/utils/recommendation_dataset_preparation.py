"""
Recommendation Dataset Preparation Utilities for KarigAI

This module provides utilities for collecting, cleaning, and preparing recommendation datasets
for learning recommendations, trend analysis, and personalized content delivery.

Task 19.1: Collect and prepare user interaction data
- Gather user learning progress and course completion data
- Collect user preferences and trade-specific interests
- Create synthetic user profiles for cold-start scenarios
- Gather content metadata (difficulty, duration, topics)
- Implement privacy-preserving data collection
"""

import os
import json
import argparse
from pathlib import Path
from typing import List, Dict, Tuple, Optional, Any
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from datetime import datetime, timedelta
import logging
import hashlib
import uuid
from dataclasses import dataclass, asdict
from enum import Enum

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TradeType(Enum):
    """Enumeration of supported trade types"""
    PLUMBER = "plumber"
    ELECTRICIAN = "electrician"
    CARPENTER = "carpenter"
    MASON = "mason"
    WELDER = "welder"
    APPLIANCE_REPAIR = "appliance_repair"
    MOBILE_REPAIR = "mobile_repair"
    FARMER = "farmer"
    ARTISAN = "artisan"
    HOMESTAY_OWNER = "homestay_owner"


class SkillLevel(Enum):
    """Enumeration of skill levels"""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"


class InteractionType(Enum):
    """Enumeration of user interaction types"""
    COURSE_VIEW = "course_view"
    COURSE_START = "course_start"
    COURSE_COMPLETE = "course_complete"
    COURSE_PAUSE = "course_pause"
    QUIZ_ATTEMPT = "quiz_attempt"
    QUIZ_PASS = "quiz_pass"
    QUIZ_FAIL = "quiz_fail"
    VIDEO_WATCH = "video_watch"
    BOOKMARK = "bookmark"
    SHARE = "share"
    RATE = "rate"
    COMMENT = "comment"
    SEARCH = "search"
    DOWNLOAD_OFFLINE = "download_offline"


@dataclass
class UserProfile:
    """User profile data structure"""
    user_id: str
    trade: TradeType
    skill_level: SkillLevel
    age: int
    location_type: str  # urban, semi-urban, rural
    primary_language: str
    secondary_languages: List[str]
    registration_date: str
    active_days: int
    total_courses_completed: int
    avg_session_duration_minutes: int
    preferred_learning_time: str
    device_type: str
    network_quality: str
    privacy_consent: bool
    data_sharing_consent: bool
    anonymized_id: str  # Privacy-preserving identifier


@dataclass
class CourseMetadata:
    """Course metadata structure"""
    course_id: str
    title: str
    category: str
    trade: TradeType
    difficulty: SkillLevel
    duration_seconds: int
    language: str
    has_video: bool
    has_quiz: bool
    has_practical: bool
    prerequisites: List[str]
    topics: List[str]
    avg_rating: float
    num_ratings: int
    completion_rate: float
    created_date: str
    content_hash: str  # For content integrity


@dataclass
class UserInteraction:
    """User interaction data structure"""
    interaction_id: str
    anonymized_user_id: str  # Privacy-preserving
    course_id: str
    interaction_type: InteractionType
    timestamp: str
    duration_seconds: int
    completion_percentage: float
    rating: Optional[int]
    quiz_score: Optional[float]
    device_type: str
    session_id: str
    location_hash: Optional[str]  # Hashed location for privacy


@dataclass
class LearningProgress:
    """Learning progress tracking structure"""
    progress_id: str
    anonymized_user_id: str
    course_id: str
    start_date: str
    last_accessed: str
    completion_percentage: float
    time_spent_seconds: int
    quiz_attempts: int
    best_quiz_score: float
    is_completed: bool
    completion_date: Optional[str]
    skill_points_earned: int
    knowledge_gaps: List[str]


class PrivacyPreservingDataCollector:
    """Privacy-preserving data collection utilities"""
    
    def __init__(self, salt: str = None):
        self.salt = salt or str(uuid.uuid4())
    
    def anonymize_user_id(self, user_id: str) -> str:
        """Create anonymized user identifier"""
        return hashlib.sha256(f"{user_id}{self.salt}".encode()).hexdigest()[:16]
    
    def hash_location(self, location: str) -> str:
        """Create hashed location identifier"""
        return hashlib.sha256(f"{location}{self.salt}".encode()).hexdigest()[:12]
    
    def remove_pii(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Remove personally identifiable information"""
        pii_fields = ['name', 'phone', 'email', 'address', 'exact_location']
        cleaned_data = data.copy()
        for field in pii_fields:
            if field in cleaned_data:
                del cleaned_data[field]
        return cleaned_data


class UserInteractionDataPreparator:
    """Prepare user interaction and learning progress datasets"""
    
    TRADES = [trade.value for trade in TradeType]
    SKILL_LEVELS = [level.value for level in SkillLevel]
    INTERACTION_TYPES = [interaction.value for interaction in InteractionType]
    
    COURSE_CATEGORIES = [
        'basic_skills', 'safety', 'tools', 'troubleshooting', 
        'advanced_techniques', 'business_skills', 'digital_literacy',
        'quality_control', 'customer_service', 'maintenance',
        'government_schemes', 'financial_planning', 'marketing'
    ]
    
    LANGUAGES = ['hi', 'en', 'ml', 'pa', 'bn', 'ta', 'te', 'gu', 'mr', 'kn']
    
    def __init__(self, output_dir: str, privacy_salt: str = None):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.privacy_collector = PrivacyPreservingDataCollector(privacy_salt)
    
    def create_synthetic_users(self, num_users: int = 1000) -> List[UserProfile]:
        """Create synthetic user profiles for cold-start scenarios"""
        users = []
        
        for i in range(num_users):
            trade = TradeType(np.random.choice(self.TRADES))
            skill_level = SkillLevel(np.random.choice(self.SKILL_LEVELS))
            primary_lang = np.random.choice(self.LANGUAGES)
            
            # Create realistic secondary language preferences
            secondary_langs = []
            if primary_lang != 'en':
                secondary_langs.append('en')
            if primary_lang != 'hi' and np.random.random() > 0.5:
                secondary_langs.append('hi')
            
            user_id = f'USER_{i:05d}'
            anonymized_id = self.privacy_collector.anonymize_user_id(user_id)
            
            user = UserProfile(
                user_id=user_id,
                trade=trade,
                skill_level=skill_level,
                age=np.random.randint(18, 65),
                location_type=np.random.choice(['urban', 'semi-urban', 'rural']),
                primary_language=primary_lang,
                secondary_languages=secondary_langs,
                registration_date=(datetime.now() - timedelta(days=np.random.randint(1, 365))).isoformat(),
                active_days=np.random.randint(1, 100),
                total_courses_completed=np.random.randint(0, 50),
                avg_session_duration_minutes=np.random.randint(5, 60),
                preferred_learning_time=np.random.choice(['morning', 'afternoon', 'evening', 'night']),
                device_type=np.random.choice(['android', 'ios', 'web']),
                network_quality=np.random.choice(['good', 'moderate', 'poor']),
                privacy_consent=True,  # All synthetic users consent
                data_sharing_consent=np.random.choice([True, False]),
                anonymized_id=anonymized_id
            )
            users.append(user)
        
        logger.info(f"Created {len(users)} synthetic user profiles")
        return users
    
    def create_synthetic_courses(self, num_courses: int = 500) -> List[CourseMetadata]:
        """Create synthetic course metadata"""
        courses = []
        
        for i in range(num_courses):
            category = np.random.choice(self.COURSE_CATEGORIES)
            trade = TradeType(np.random.choice(self.TRADES))
            difficulty = SkillLevel(np.random.choice(self.SKILL_LEVELS))
            language = np.random.choice(self.LANGUAGES)
            
            # Create realistic course titles
            title_templates = [
                f"{trade.value.replace('_', ' ').title()} - {category.replace('_', ' ').title()}",
                f"Learn {category.replace('_', ' ').title()} for {trade.value.replace('_', ' ').title()}",
                f"{difficulty.value.title()} {trade.value.replace('_', ' ').title()} Skills",
                f"Master {category.replace('_', ' ').title()} Techniques"
            ]
            title = np.random.choice(title_templates) + f" (Part {i % 10 + 1})"
            
            # Generate content hash for integrity
            content_hash = hashlib.md5(f"{title}{category}{trade.value}".encode()).hexdigest()[:16]
            
            course = CourseMetadata(
                course_id=f'COURSE_{i:05d}',
                title=title,
                category=category,
                trade=trade,
                difficulty=difficulty,
                duration_seconds=np.random.randint(30, 300),
                language=language,
                has_video=np.random.choice([True, False]),
                has_quiz=np.random.choice([True, False]),
                has_practical=np.random.choice([True, False]),
                prerequisites=[],
                topics=[category, trade.value],
                avg_rating=np.random.uniform(3.0, 5.0),
                num_ratings=np.random.randint(0, 1000),
                completion_rate=np.random.uniform(0.3, 0.95),
                created_date=(datetime.now() - timedelta(days=np.random.randint(1, 730))).isoformat(),
                content_hash=content_hash
            )
            
            # Add prerequisites for advanced courses
            if difficulty in [SkillLevel.ADVANCED, SkillLevel.EXPERT] and i > 10:
                num_prereqs = np.random.randint(1, min(4, i // 10))
                course.prerequisites = [f'COURSE_{np.random.randint(0, i):05d}' for _ in range(num_prereqs)]
            
            courses.append(course)
        
        logger.info(f"Created {len(courses)} synthetic courses")
        return courses
    
    def create_synthetic_interactions(self, users: List[UserProfile], courses: List[CourseMetadata], 
                                     num_interactions: int = 50000) -> List[UserInteraction]:
        """Create synthetic user-course interactions"""
        interactions = []
        
        for _ in range(num_interactions):
            user = np.random.choice(users)
            course = np.random.choice(courses)
            interaction_type = InteractionType(np.random.choice(self.INTERACTION_TYPES))
            
            # Create realistic interaction patterns based on user preferences
            timestamp = datetime.now() - timedelta(days=np.random.randint(0, 365))
            
            # Adjust interaction probability based on trade matching
            if user.trade == course.trade:
                # Higher probability of interaction for matching trades
                if np.random.random() < 0.3:  # Skip 70% of non-matching interactions
                    continue
            
            duration = 0
            completion_pct = 0
            if interaction_type in [InteractionType.COURSE_VIEW, InteractionType.VIDEO_WATCH]:
                duration = np.random.randint(10, course.duration_seconds)
                completion_pct = min(1.0, duration / course.duration_seconds + np.random.uniform(-0.1, 0.1))
            
            rating = None
            if interaction_type == InteractionType.RATE:
                # Bias ratings based on course quality and user satisfaction
                base_rating = course.avg_rating + np.random.uniform(-1, 1)
                rating = max(1, min(5, int(base_rating)))
            
            quiz_score = None
            if interaction_type in [InteractionType.QUIZ_ATTEMPT, InteractionType.QUIZ_PASS, InteractionType.QUIZ_FAIL]:
                if interaction_type == InteractionType.QUIZ_PASS:
                    quiz_score = np.random.uniform(0.7, 1.0)
                elif interaction_type == InteractionType.QUIZ_FAIL:
                    quiz_score = np.random.uniform(0, 0.6)
                else:
                    quiz_score = np.random.uniform(0, 1.0)
            
            # Create hashed location for privacy
            location_hash = None
            if np.random.random() > 0.7:  # Only 30% of interactions have location
                location_hash = self.privacy_collector.hash_location(f"{user.location_type}_{np.random.randint(1, 100)}")
            
            interaction = UserInteraction(
                interaction_id=f'INT_{len(interactions):08d}',
                anonymized_user_id=user.anonymized_id,
                course_id=course.course_id,
                interaction_type=interaction_type,
                timestamp=timestamp.isoformat(),
                duration_seconds=duration,
                completion_percentage=completion_pct,
                rating=rating,
                quiz_score=quiz_score,
                device_type=user.device_type,
                session_id=f'SESSION_{np.random.randint(0, 10000):06d}',
                location_hash=location_hash
            )
            
            interactions.append(interaction)
        
        logger.info(f"Created {len(interactions)} synthetic interactions")
        return interactions
    
    def create_learning_progress(self, users: List[UserProfile], courses: List[CourseMetadata], 
                                 interactions: List[UserInteraction]) -> List[LearningProgress]:
        """Create learning progress records from interactions"""
        progress_records = []
        
        # Group interactions by user and course
        user_course_interactions = {}
        for interaction in interactions:
            key = (interaction.anonymized_user_id, interaction.course_id)
            if key not in user_course_interactions:
                user_course_interactions[key] = []
            user_course_interactions[key].append(interaction)
        
        # Create progress records
        for (user_id, course_id), user_interactions in user_course_interactions.items():
            # Sort interactions by timestamp
            user_interactions.sort(key=lambda x: x.timestamp)
            
            start_date = user_interactions[0].timestamp
            last_accessed = user_interactions[-1].timestamp
            
            # Calculate progress metrics
            total_time = sum(i.duration_seconds for i in user_interactions)
            completion_percentages = [i.completion_percentage for i in user_interactions if i.completion_percentage > 0]
            max_completion = max(completion_percentages) if completion_percentages else 0
            
            # Quiz metrics
            quiz_interactions = [i for i in user_interactions if i.quiz_score is not None]
            quiz_attempts = len(quiz_interactions)
            best_quiz_score = max([i.quiz_score for i in quiz_interactions]) if quiz_interactions else 0
            
            # Determine completion status
            is_completed = any(i.interaction_type == InteractionType.COURSE_COMPLETE for i in user_interactions)
            completion_date = None
            if is_completed:
                complete_interactions = [i for i in user_interactions if i.interaction_type == InteractionType.COURSE_COMPLETE]
                completion_date = complete_interactions[0].timestamp if complete_interactions else None
            
            # Calculate skill points (simple heuristic)
            skill_points = int(max_completion * 100 + best_quiz_score * 50)
            if is_completed:
                skill_points += 100
            
            # Identify knowledge gaps (simplified)
            knowledge_gaps = []
            if best_quiz_score < 0.7:
                knowledge_gaps.append("quiz_performance")
            if max_completion < 0.8:
                knowledge_gaps.append("content_completion")
            if total_time < 60:  # Less than 1 minute total
                knowledge_gaps.append("engagement_time")
            
            progress = LearningProgress(
                progress_id=f'PROG_{len(progress_records):08d}',
                anonymized_user_id=user_id,
                course_id=course_id,
                start_date=start_date,
                last_accessed=last_accessed,
                completion_percentage=max_completion,
                time_spent_seconds=total_time,
                quiz_attempts=quiz_attempts,
                best_quiz_score=best_quiz_score,
                is_completed=is_completed,
                completion_date=completion_date,
                skill_points_earned=skill_points,
                knowledge_gaps=knowledge_gaps
            )
            
            progress_records.append(progress)
        
        logger.info(f"Created {len(progress_records)} learning progress records")
        return progress_records
    
    def create_user_preferences(self, users: List[UserProfile], interactions: List[UserInteraction]) -> List[Dict]:
        """Extract user preferences from interaction patterns"""
        preferences = []
        
        # Group interactions by user
        user_interactions = {}
        for interaction in interactions:
            if interaction.anonymized_user_id not in user_interactions:
                user_interactions[interaction.anonymized_user_id] = []
            user_interactions[interaction.anonymized_user_id].append(interaction)
        
        for user in users:
            user_ints = user_interactions.get(user.anonymized_id, [])
            
            # Analyze interaction patterns
            interaction_counts = {}
            for interaction in user_ints:
                int_type = interaction.interaction_type.value
                interaction_counts[int_type] = interaction_counts.get(int_type, 0) + 1
            
            # Calculate preferences
            total_interactions = len(user_ints)
            if total_interactions == 0:
                continue
            
            # Time preferences
            interaction_hours = []
            for interaction in user_ints:
                try:
                    dt = datetime.fromisoformat(interaction.timestamp.replace('Z', '+00:00'))
                    interaction_hours.append(dt.hour)
                except:
                    continue
            
            preferred_hour = max(set(interaction_hours), key=interaction_hours.count) if interaction_hours else 12
            
            # Content preferences
            video_interactions = len([i for i in user_ints if i.interaction_type == InteractionType.VIDEO_WATCH])
            quiz_interactions = len([i for i in user_ints if i.interaction_type in [InteractionType.QUIZ_ATTEMPT, InteractionType.QUIZ_PASS]])
            
            preference = {
                'anonymized_user_id': user.anonymized_id,
                'trade': user.trade.value,
                'skill_level': user.skill_level.value,
                'primary_language': user.primary_language,
                'preferred_hour': preferred_hour,
                'prefers_video': video_interactions / total_interactions > 0.3,
                'prefers_quizzes': quiz_interactions / total_interactions > 0.2,
                'avg_session_length': np.mean([i.duration_seconds for i in user_ints if i.duration_seconds > 0]) if user_ints else 0,
                'engagement_score': min(1.0, total_interactions / 50),  # Normalized engagement
                'completion_rate': len([i for i in user_ints if i.interaction_type == InteractionType.COURSE_COMPLETE]) / max(1, len(set(i.course_id for i in user_ints))),
                'device_preference': user.device_type,
                'network_quality': user.network_quality
            }
            
            preferences.append(preference)
        
        logger.info(f"Created {len(preferences)} user preference profiles")
        return preferences
    
    def save_datasets(self, users: List[UserProfile], courses: List[CourseMetadata], 
                      interactions: List[UserInteraction], progress: List[LearningProgress],
                      preferences: List[Dict]):
        """Save all datasets to files"""
        
        # Convert dataclasses to dictionaries
        users_data = [asdict(user) for user in users]
        courses_data = [asdict(course) for course in courses]
        interactions_data = [asdict(interaction) for interaction in interactions]
        progress_data = [asdict(prog) for prog in progress]
        
        # Convert enums to strings for JSON serialization
        for user_data in users_data:
            user_data['trade'] = user_data['trade'].value if hasattr(user_data['trade'], 'value') else user_data['trade']
            user_data['skill_level'] = user_data['skill_level'].value if hasattr(user_data['skill_level'], 'value') else user_data['skill_level']
        
        for course_data in courses_data:
            course_data['trade'] = course_data['trade'].value if hasattr(course_data['trade'], 'value') else course_data['trade']
            course_data['difficulty'] = course_data['difficulty'].value if hasattr(course_data['difficulty'], 'value') else course_data['difficulty']
        
        for interaction_data in interactions_data:
            interaction_data['interaction_type'] = interaction_data['interaction_type'].value if hasattr(interaction_data['interaction_type'], 'value') else interaction_data['interaction_type']
        
        # Save as JSON files
        datasets = {
            'users.json': users_data,
            'courses.json': courses_data,
            'interactions.json': interactions_data,
            'learning_progress.json': progress_data,
            'user_preferences.json': preferences
        }
        
        for filename, data in datasets.items():
            filepath = self.output_dir / filename
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            logger.info(f"Saved {len(data)} records to {filepath}")
        
        # Save as CSV files for easier analysis
        try:
            pd.DataFrame(users_data).to_csv(self.output_dir / 'users.csv', index=False)
            pd.DataFrame(courses_data).to_csv(self.output_dir / 'courses.csv', index=False)
            pd.DataFrame(interactions_data).to_csv(self.output_dir / 'interactions.csv', index=False)
            pd.DataFrame(progress_data).to_csv(self.output_dir / 'learning_progress.csv', index=False)
            pd.DataFrame(preferences).to_csv(self.output_dir / 'user_preferences.csv', index=False)
            logger.info("Saved CSV versions of all datasets")
        except Exception as e:
            logger.warning(f"Could not save CSV files: {e}")
    
    def create_train_test_splits(self):
        """Create train/test splits for machine learning"""
        
        # Load interaction data
        interactions_file = self.output_dir / 'interactions.json'
        if not interactions_file.exists():
            logger.error("Interactions file not found. Run data generation first.")
            return
        
        with open(interactions_file, 'r') as f:
            interactions = json.load(f)
        
        # Create train/test split (80/20)
        train_interactions, test_interactions = train_test_split(
            interactions, test_size=0.2, random_state=42
        )
        
        # Save splits
        with open(self.output_dir / 'train_interactions.json', 'w') as f:
            json.dump(train_interactions, f, indent=2)
        
        with open(self.output_dir / 'test_interactions.json', 'w') as f:
            json.dump(test_interactions, f, indent=2)
        
        logger.info(f"Created train/test splits: {len(train_interactions)} train, {len(test_interactions)} test")
    
    def generate_complete_dataset(self, num_users: int = 1000, num_courses: int = 500, 
                                  num_interactions: int = 50000):
        """Generate complete recommendation dataset"""
        logger.info("Starting complete dataset generation...")
        
        # Generate all data
        users = self.create_synthetic_users(num_users)
        courses = self.create_synthetic_courses(num_courses)
        interactions = self.create_synthetic_interactions(users, courses, num_interactions)
        progress = self.create_learning_progress(users, courses, interactions)
        preferences = self.create_user_preferences(users, interactions)
        
        # Save datasets
        self.save_datasets(users, courses, interactions, progress, preferences)
        
        # Create train/test splits
        self.create_train_test_splits()
        
        # Generate summary statistics
        self.generate_dataset_summary()
        
        logger.info("Dataset generation completed successfully!")
    
    def generate_dataset_summary(self):
        """Generate summary statistics for the dataset"""
        summary = {
            'generation_date': datetime.now().isoformat(),
            'privacy_preserving': True,
            'anonymization_method': 'SHA256 hashing with salt',
            'datasets': {}
        }
        
        # Analyze each dataset
        dataset_files = ['users.json', 'courses.json', 'interactions.json', 'learning_progress.json', 'user_preferences.json']
        
        for filename in dataset_files:
            filepath = self.output_dir / filename
            if filepath.exists():
                with open(filepath, 'r') as f:
                    data = json.load(f)
                
                summary['datasets'][filename] = {
                    'record_count': len(data),
                    'file_size_mb': filepath.stat().st_size / (1024 * 1024),
                    'sample_fields': list(data[0].keys()) if data else []
                }
        
        # Save summary
        with open(self.output_dir / 'dataset_summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        
        logger.info("Generated dataset summary")


def main():
    """Main function for command-line usage"""
    parser = argparse.ArgumentParser(description='Generate recommendation datasets for KarigAI')
    parser.add_argument('--output-dir', default='./data/recommendation_datasets', 
                        help='Output directory for datasets')
    parser.add_argument('--num-users', type=int, default=1000, 
                        help='Number of synthetic users to generate')
    parser.add_argument('--num-courses', type=int, default=500, 
                        help='Number of synthetic courses to generate')
    parser.add_argument('--num-interactions', type=int, default=50000, 
                        help='Number of synthetic interactions to generate')
    parser.add_argument('--privacy-salt', default=None, 
                        help='Salt for privacy-preserving hashing')
    
    args = parser.parse_args()
    
    # Create data preparator
    preparator = UserInteractionDataPreparator(args.output_dir, args.privacy_salt)
    
    # Generate complete dataset
    preparator.generate_complete_dataset(
        num_users=args.num_users,
        num_courses=args.num_courses,
        num_interactions=args.num_interactions
    )


if __name__ == "__main__":
    main()