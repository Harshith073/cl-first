import csv
import io
from datetime import datetime
from typing import List, Dict

class CSVHandler:
    """Handle CSV import and export operations for expenses"""

    @staticmethod
    def parse_csv(csv_content: str) -> List[Dict]:
        """
        Parse CSV content and return list of expense dictionaries.

        Expected CSV format:
        date,description,amount,category,notes

        Args:
            csv_content: CSV file content as string

        Returns:
            List of expense dictionaries

        Raises:
            ValueError: If CSV format is invalid
        """
        expenses = []
        csv_file = io.StringIO(csv_content)
        reader = csv.DictReader(csv_file)

        required_fields = ['date', 'description', 'amount']

        for idx, row in enumerate(reader, start=2):  # Start at 2 to account for header
            # Validate required fields
            missing_fields = [field for field in required_fields if field not in row or not row[field]]
            if missing_fields:
                raise ValueError(f"Row {idx}: Missing required fields: {', '.join(missing_fields)}")

            try:
                # Parse date
                date_str = row['date'].strip()
                try:
                    date = datetime.strptime(date_str, '%Y-%m-%d').date()
                except ValueError:
                    try:
                        date = datetime.strptime(date_str, '%m/%d/%Y').date()
                    except ValueError:
                        raise ValueError(f"Row {idx}: Invalid date format. Use YYYY-MM-DD or MM/DD/YYYY")

                # Parse amount
                amount_str = row['amount'].strip().replace('$', '').replace(',', '')
                try:
                    amount = float(amount_str)
                    if amount < 0:
                        raise ValueError(f"Row {idx}: Amount cannot be negative")
                except ValueError:
                    raise ValueError(f"Row {idx}: Invalid amount format")

                # Build expense dictionary
                expense = {
                    'date': date.isoformat(),
                    'description': row['description'].strip(),
                    'amount': amount,
                    'category': row.get('category', '').strip() or None,
                    'notes': row.get('notes', '').strip() or None,
                    'is_recurring': row.get('is_recurring', '').strip().lower() in ['true', '1', 'yes']
                }

                expenses.append(expense)

            except Exception as e:
                raise ValueError(f"Row {idx}: {str(e)}")

        if not expenses:
            raise ValueError("CSV file is empty or contains no valid data")

        return expenses

    @staticmethod
    def generate_csv(expenses: List[Dict]) -> str:
        """
        Generate CSV content from list of expenses.

        Args:
            expenses: List of expense dictionaries

        Returns:
            CSV content as string
        """
        if not expenses:
            return "date,description,amount,category,notes,is_recurring\n"

        output = io.StringIO()
        fieldnames = ['date', 'description', 'amount', 'category', 'notes', 'is_recurring']
        writer = csv.DictWriter(output, fieldnames=fieldnames)

        writer.writeheader()

        for expense in expenses:
            row = {
                'date': expense.get('date', ''),
                'description': expense.get('description', ''),
                'amount': expense.get('amount', 0),
                'category': expense.get('category', ''),
                'notes': expense.get('notes', ''),
                'is_recurring': expense.get('is_recurring', False)
            }
            writer.writerow(row)

        return output.getvalue()

    @staticmethod
    def validate_csv_format(csv_content: str) -> Dict:
        """
        Validate CSV format and return validation results.

        Args:
            csv_content: CSV file content as string

        Returns:
            Dictionary with validation results
        """
        try:
            csv_file = io.StringIO(csv_content)
            reader = csv.DictReader(csv_file)

            # Check if file has headers
            if not reader.fieldnames:
                return {
                    'valid': False,
                    'error': 'CSV file has no headers'
                }

            # Check for required fields
            required_fields = ['date', 'description', 'amount']
            missing_fields = [field for field in required_fields if field not in reader.fieldnames]

            if missing_fields:
                return {
                    'valid': False,
                    'error': f'Missing required columns: {", ".join(missing_fields)}',
                    'required_fields': required_fields,
                    'found_fields': list(reader.fieldnames)
                }

            # Try to parse the file
            try:
                expenses = CSVHandler.parse_csv(csv_content)
                return {
                    'valid': True,
                    'row_count': len(expenses),
                    'message': f'Valid CSV with {len(expenses)} expenses'
                }
            except ValueError as e:
                return {
                    'valid': False,
                    'error': str(e)
                }

        except Exception as e:
            return {
                'valid': False,
                'error': f'Failed to read CSV: {str(e)}'
            }
