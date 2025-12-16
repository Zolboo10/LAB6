"""
Монгол Аялахуй систем
LAB6 – Pair Programming, Code Review, Coding Convention

Энэхүү модуль нь:
- Хэрэглэгч (User)
- Аяллын байршил (Destination)
- Сэтгэгдэл (Review)
- Үйлчилгээний давхарга (Service layer)
агуулна.
"""

from typing import List, Optional


# =========================
# User Model
# =========================
class User:
    """Системийн хэрэглэгч"""

    def __init__(self, user_id: int, name: str, email: str):
        if not name:
            raise ValueError("Хэрэглэгчийн нэр хоосон байж болохгүй")

        if "@" not in email:
            raise ValueError("Email буруу форматтай байна")

        self.user_id = user_id
        self.name = name
        self.email = email

    def update_email(self, new_email: str) -> None:
        """Хэрэглэгчийн email шинэчлэх"""
        if "@" not in new_email:
            raise ValueError("Email буруу форматтай байна")
        self.email = new_email

    def __repr__(self) -> str:
        return f"User(id={self.user_id}, name={self.name})"


# =========================
# Destination Model
# =========================
class Destination:
    """Монголын аяллын байршил"""

    def __init__(
        self,
        destination_id: int,
        name: str,
        province: str,
        description: str,
    ):
        if not name:
            raise ValueError("Байршлын нэр заавал байна")

        if not province:
            raise ValueError("Аймаг заавал байна")

        self.destination_id = destination_id
        self.name = name
        self.province = province
        self.description = description

        self.rating: float = 0.0
        self.review_count: int = 0
        self.reviews: List["Review"] = []

    def update_description(self, new_description: str) -> None:
        """Байршлын тайлбар шинэчлэх"""
        if len(new_description) > 500:
            raise ValueError("Тайлбар 500 тэмдэгтээс их байж болохгүй")
        self.description = new_description

    def add_rating(self, rating: int) -> None:
        """Дундаж үнэлгээ тооцоолох"""
        if rating < 1 or rating > 5:
            raise ValueError("Үнэлгээ 1-5 хооронд байна")

        total_rating = self.rating * self.review_count
        self.review_count += 1
        self.rating = (total_rating + rating) / self.review_count

    def __repr__(self) -> str:
        return f"{self.name} ({self.province}) - ⭐ {self.rating:.1f}"


# =========================
# Review Model
# =========================
class Review:
    """Аяллын сэтгэгдэл"""

    def __init__(
        self,
        user: User,
        destination: Destination,
        comment: str,
        rating: int,
    ):
        if not comment:
            raise ValueError("Сэтгэгдэл хоосон байж болохгүй")

        self.user = user
        self.destination = destination
        self.comment = comment
        self.rating = rating

        destination.add_rating(rating)
        destination.reviews.append(self)

    def __repr__(self) -> str:
        return f"{self.user.name}: {self.rating}⭐"


# =========================
# Service Layer
# =========================
class TravelService:
    """
    Монгол Аялахуй үйлчилгээний үндсэн логик
    Pair Programming аргаар хөгжүүлсэн (Self-review хийсэн)
    """

    def __init__(self):
        self.users: List[User] = []
        self.destinations: List[Destination] = []

    # -------- USER --------
    def register_user(self, name: str, email: str) -> User:
        user_id = len(self.users) + 1
        user = User(user_id, name, email)
        self.users.append(user)
        return user

    def find_user_by_id(self, user_id: int) -> Optional[User]:
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    # -------- DESTINATION --------
    def add_destination(
        self,
        name: str,
        province: str,
        description: str,
    ) -> Destination:
        destination_id = len(self.destinations) + 1
        destination = Destination(
            destination_id,
            name,
            province,
            description,
        )
        self.destinations.append(destination)
        return destination

    def get_destinations_by_province(self, province: str) -> List[Destination]:
        result = []
        for destination in self.destinations:
            if destination.province.lower() == province.lower():
                result.append(destination)
        return result

    def get_top_destinations(self, min_reviews: int = 1) -> List[Destination]:
        """Олон үнэлгээтэй байршлууд"""
        return [
            d for d in self.destinations
            if d.review_count >= min_reviews
        ]

    # -------- REVIEW --------
    def add_review(
        self,
        user_id: int,
        destination_id: int,
        comment: str,
        rating: int,
    ) -> Review:
        user = self.find_user_by_id(user_id)
        if not user:
            raise ValueError("Хэрэглэгч олдсонгүй")

        destination = self._find_destination_by_id(destination_id)
        if not destination:
            raise ValueError("Байршил олдсонгүй")

        return Review(user, destination, comment, rating)

    def _find_destination_by_id(self, destination_id: int) -> Optional[Destination]:
        for destination in self.destinations:
            if destination.destination_id == destination_id:
                return destination
        return None


# =========================
# Demo usage (LAB тайланд ашиглаж болно)
# =========================
if __name__ == "__main__":
    service = TravelService()

    user1 = service.register_user("Бат", "bat@mail.com")
    user2 = service.register_user("Сараа", "saraa@mail.com")

    dest1 = service.add_destination(
        "Хөвсгөл нуур",
        "Хөвсгөл",
        "Монголын хамгийн цэнгэг уст нуур",
    )

    dest2 = service.add_destination(
        "Тэрэлж",
        "Төв",
        "Уул, хад, байгалийн цогцолборт газар",
    )

    service.add_review(user1.user_id, dest1.destination_id, "Маш гоё!", 5)
    service.add_review(user2.user_id, dest1.destination_id, "Сайхан аялал", 4)

    for d in service.destinations:
        print(d)
