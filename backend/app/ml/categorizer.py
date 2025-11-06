import re
from typing import List, Dict

class ExpenseCategorizer:
    """
    ML-based expense categorizer using keyword matching and pattern recognition.
    In production, this could be replaced with a trained ML model.
    """

    def __init__(self):
        self.categories = {
            'Food & Dining': [
                'restaurant', 'cafe', 'coffee', 'starbucks', 'mcdonalds', 'pizza',
                'burger', 'food', 'dining', 'lunch', 'dinner', 'breakfast',
                'grocery', 'supermarket', 'walmart', 'target', 'whole foods',
                'trader joes', 'safeway', 'kroger', 'publix'
            ],
            'Transportation': [
                'uber', 'lyft', 'taxi', 'gas', 'fuel', 'parking', 'metro',
                'subway', 'bus', 'train', 'airline', 'flight', 'car', 'vehicle',
                'shell', 'chevron', 'exxon', 'bp', 'mobil'
            ],
            'Shopping': [
                'amazon', 'ebay', 'shop', 'store', 'mall', 'clothing', 'shoes',
                'electronics', 'best buy', 'apple store', 'nike', 'zara', 'h&m',
                'macy', 'nordstrom', 'walmart', 'target'
            ],
            'Entertainment': [
                'movie', 'cinema', 'theater', 'netflix', 'spotify', 'hulu',
                'disney', 'gaming', 'game', 'concert', 'event', 'ticket',
                'entertainment', 'amusement', 'park'
            ],
            'Utilities': [
                'electric', 'electricity', 'water', 'gas', 'internet', 'phone',
                'mobile', 'verizon', 'at&t', 'comcast', 'spectrum', 'utility',
                'cable', 'wireless'
            ],
            'Healthcare': [
                'doctor', 'hospital', 'pharmacy', 'cvs', 'walgreens', 'medical',
                'health', 'dental', 'dentist', 'clinic', 'prescription', 'medicine'
            ],
            'Housing': [
                'rent', 'mortgage', 'lease', 'apartment', 'home', 'property',
                'insurance', 'maintenance', 'repair', 'hoa'
            ],
            'Education': [
                'school', 'university', 'college', 'tuition', 'books', 'course',
                'education', 'learning', 'training', 'class'
            ],
            'Personal Care': [
                'salon', 'haircut', 'spa', 'gym', 'fitness', 'beauty', 'cosmetic',
                'grooming', 'massage'
            ],
            'Travel': [
                'hotel', 'airbnb', 'booking', 'vacation', 'trip', 'travel',
                'resort', 'motel', 'hostel'
            ],
            'Subscriptions': [
                'subscription', 'membership', 'monthly', 'annual', 'prime',
                'premium', 'plan'
            ],
            'Other': []
        }

    def categorize(self, description: str, amount: float = None) -> str:
        """
        Categorize an expense based on its description and optionally amount.

        Args:
            description: Expense description
            amount: Expense amount (optional, for future ML enhancements)

        Returns:
            Category name
        """
        if not description:
            return 'Other'

        description_lower = description.lower()

        # Score each category based on keyword matches
        scores = {}
        for category, keywords in self.categories.items():
            if category == 'Other':
                continue

            score = 0
            for keyword in keywords:
                if keyword in description_lower:
                    # Exact match gets higher score
                    if keyword == description_lower:
                        score += 10
                    # Word boundary match
                    elif re.search(r'\b' + re.escape(keyword) + r'\b', description_lower):
                        score += 5
                    # Partial match
                    else:
                        score += 2

            if score > 0:
                scores[category] = score

        # Return category with highest score
        if scores:
            return max(scores, key=scores.get)

        return 'Other'

    def categorize_batch(self, expenses: List[Dict]) -> List[Dict]:
        """
        Categorize multiple expenses at once.

        Args:
            expenses: List of expense dictionaries with 'description' and optionally 'amount'

        Returns:
            List of expense dictionaries with added 'category' field
        """
        categorized = []
        for expense in expenses:
            description = expense.get('description', '')
            amount = expense.get('amount')
            category = self.categorize(description, amount)

            expense_copy = expense.copy()
            expense_copy['category'] = category
            categorized.append(expense_copy)

        return categorized

    def get_category_confidence(self, description: str) -> Dict[str, float]:
        """
        Get confidence scores for all categories.

        Args:
            description: Expense description

        Returns:
            Dictionary of category names and confidence scores (0-1)
        """
        if not description:
            return {'Other': 1.0}

        description_lower = description.lower()
        scores = {}

        for category, keywords in self.categories.items():
            if category == 'Other':
                continue

            score = 0
            for keyword in keywords:
                if keyword in description_lower:
                    if keyword == description_lower:
                        score += 10
                    elif re.search(r'\b' + re.escape(keyword) + r'\b', description_lower):
                        score += 5
                    else:
                        score += 2

            scores[category] = score

        # Normalize scores to 0-1 range
        max_score = max(scores.values()) if scores else 0
        if max_score > 0:
            normalized = {cat: score / max_score for cat, score in scores.items()}
        else:
            normalized = {'Other': 1.0}

        return normalized
