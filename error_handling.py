"""
Error Handling Framework Brief
Custom Exception Classes with try/except/finally lifecycle
"""


# ============================================================
# Custom Exception Classes
# ============================================================

class ProSensiaBaseError(Exception):
    """Base exception for all ProSensia domain errors."""
    def __init__(self, message: str, error_code: str = None, details: dict = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.details = details or {}


class DataValidationError(ProSensiaBaseError):
    """Raised when data validation fails."""
    pass


class DatabaseConnectionError(ProSensiaBaseError):
    """Raised when database connection fails."""
    pass


class APIRateLimitError(ProSensiaBaseError):
    """Raised when API rate limit is exceeded."""
    pass


# ============================================================
# Server with try/except/finally Lifecycle
# ============================================================

class ServerRuntime:
    """Server that stays ACTIVE even after errors."""
    
    def __init__(self, name: str):
        self.name = name
        self.is_running = False
    
    def start(self) -> None:
        """Start server with proper error handling."""
        print(f"\n🚀 Starting server: {self.name}")
        self.is_running = True
        self._run_loop()
    
    def _run_loop(self) -> None:
        """Main loop with try/except/finally - Server never crashes!"""
        import time
        
        for i in range(5):  # 5 iterations
            try:
                print(f"\n--- Iteration {i+1} ---")
                self._process_request()
                
            except DataValidationError as e:
                print(f"⚠️ Data validation failed: {e}")
                print("   → Continuing with next request...")
                # Server stays ACTIVE
                
            except DatabaseConnectionError as e:
                print(f"⚠️ Database error: {e}")
                print("   → Retrying...")
                # Server stays ACTIVE
                
            except APIRateLimitError as e:
                print(f"⚠️ API rate limit: {e}")
                print("   → Waiting 2 seconds...")
                time.sleep(2)
                # Server stays ACTIVE
                
            except Exception as e:
                print(f"❌ UNEXPECTED ERROR: {type(e).__name__}: {e}")
                print(f"   → Server {self.name} is still running!")
                # Server stays ACTIVE - NEVER CRASHES!
                
            finally:
                # THIS ALWAYS RUNS - even after errors!
                print(f"   💓 Heartbeat: {self.name} alive")
            
            time.sleep(1)
        
        print(f"\n✅ Server {self.name} completed all iterations")
    
    def _process_request(self) -> None:
        """Simulate request that may fail."""
        import random
        
        error_type = random.choice([1, 2, 3, 4])
        
        if error_type == 1:
            raise DataValidationError(
                "Invalid user data",
                error_code="VAL_001",
                details={"field": "email"}
            )
        elif error_type == 2:
            raise DatabaseConnectionError(
                "Cannot connect to database",
                error_code="DB_101"
            )
        elif error_type == 3:
            raise APIRateLimitError(
                "Rate limit exceeded",
                error_code="API_429"
            )
        else:
            print("   ✅ Request processed successfully!")


def main() -> None:
    """Demonstrate error handling framework."""
    print("\n" + "="*50)
    print("ERROR HANDLING FRAMEWORK DEMONSTRATION")
    print("="*50)
    print("\n📌 Server will handle ALL errors and NEVER crash!")
    
    server = ServerRuntime("ProSensia-API-Server")
    server.start()
    
    print("\n" + "="*50)
    print("KEY TAKEAWAYS")
    print("="*50)
    print("""
    ✅ Custom Exceptions: Domain-specific error classes
    ✅ try/except: Catches and handles errors gracefully
    ✅ finally: Always executes (cleanup, heartbeat)
    ✅ Generic Exception: Catches UNEXPECTED errors
    ✅ Server stays ACTIVE after EVERY error type
    """)


if __name__ == "__main__":
    main()