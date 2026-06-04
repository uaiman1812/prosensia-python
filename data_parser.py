from typing import List, Dict, Any, Optional
import json
from datetime import datetime


class DataParser:
    
    def __init__(self, data_source: str, verbose: bool = False) -> None:
        self.data_source: str = data_source
        self.verbose: bool = verbose
        self.parsed_data: List[Dict[str, Any]] = []
        
    def _log(self, message: str) -> None:
        if self.verbose:
            timestamp: str = datetime.now().strftime("%H:%M:%S")
            print(f"[{timestamp}] {message}")
    
    def load_data(self) -> List[Dict[str, Any]]:
        self._log(f"Loading data from: {self.data_source}")
        
        # Clean the input - remove extra spaces and newlines
        cleaned_data = self.data_source.strip()
        self._log("Data cleaned successfully")
        
        try:
            parsed: List[Dict[str, Any]] = json.loads(cleaned_data)
            self.parsed_data = parsed
            self._log(f"Successfully parsed {len(parsed)} items")
            return parsed
        except json.JSONDecodeError as e:
            self._log(f"JSON parsing failed: {str(e)}")
            raise
    
    def validate_item(self, item: Dict[str, Any], required_keys: List[str]) -> bool:
        for key in required_keys:
            if key not in item:
                self._log(f"Missing required key: {key}")
                return False
        return True
    
    def transform_data(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        transformed: List[Dict[str, Any]] = []
        
        for idx, item in enumerate(items):
            transformed_item: Dict[str, Any] = {
                **item,
                '_metadata': {
                    'index': idx,
                    'parsed_at': datetime.now().isoformat(),
                    'version': '1.0.0'
                }
            }
            transformed.append(transformed_item)
        
        self._log(f"Transformed {len(transformed)} items")
        return transformed
    
    def run(self, required_keys: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        if required_keys is None:
            required_keys = ['id', 'name']
        
        self._log("Starting data processing pipeline")
        
        data: List[Dict[str, Any]] = self.load_data()
        
        valid_items: List[Dict[str, Any]] = []
        for item in data:
            if self.validate_item(item, required_keys):
                valid_items.append(item)
        
        self._log(f"Valid items: {len(valid_items)} out of {len(data)}")
        
        result: List[Dict[str, Any]] = self.transform_data(valid_items)
        
        self._log("Data processing complete")
        return result


def main() -> None:
    # Sample data - single line string
    sample_json: str = '[{"id": 1, "name": "ProSensia Task 1", "status": "completed"}, {"id": 2, "name": "ProSensia Task 2", "status": "in-progress"}, {"id": 3, "status": "pending"}]'
    
    parser: DataParser = DataParser(sample_json, verbose=True)
    
    try:
        result: List[Dict[str, Any]] = parser.run(required_keys=['id', 'name'])
        print("\n✅ SUCCESS: Data parsed successfully!")
        print(f"📊 Result: {len(result)} valid items")
        
        for item in result:
            print(f"   - ID: {item.get('id')}, Name: {item.get('name', 'N/A')}")
            
    except json.JSONDecodeError as e:
        print(f"❌ ERROR: Invalid JSON - {e}")
    except Exception as e:
        print(f"❌ ERROR: Unexpected error - {e}")


if __name__ == "__main__":
    main()