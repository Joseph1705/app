from models.user_model import UserModel

class AuthController:
    """Handles authentication business logic"""

    def __init__(self):
        self.current_user = None

    def register_user(self, full_name, email, password, confirm_password):
        """Register a new user"""
        # Validation
        if not full_name or not email or not password or not confirm_password:
            return False, "Please fill in all fields"

        if len(full_name.strip()) < 2:
            return False, "Full name must be at least 2 characters"

        if "@" not in email or "." not in email:
            return False, "Please enter a valid email address"

        if len(password) < 6:
            return False, "Password must be at least 6 characters"

        if password != confirm_password:
            return False, "Passwords do not match"

        # Check if user already exists
        if UserModel.user_exists(email):
            return False, "An account with this email already exists"

        # Create the user
        user_id = UserModel.create_user(full_name.strip(), email.lower().strip(), password)
        if user_id:
            # Auto-login after successful registration
            user = UserModel.get_user_by_id(user_id)
            self.current_user = user
            return True, user
        else:
            return False, "Failed to create account. Please try again."

    def login_user(self, email, password):
        """Authenticate user login"""
        # Validation
        if not email or not password:
            return False, "Please enter both email and password"

        if "@" not in email or "." not in email:
            return False, "Please enter a valid email address"

        # Attempt authentication
        user = UserModel.authenticate_user(email.lower().strip(), password)
        if user:
            self.current_user = user
            return True, user
        else:
            return False, "Invalid email or password"

    def logout_user(self):
        """Logout current user"""
        self.current_user = None

    def is_authenticated(self):
        """Check if user is currently logged in"""
        return self.current_user is not None

    def get_current_user(self):
        """Get current user data"""
        return self.current_user

    def get_current_user_id(self):
        """Get current user ID"""
        return self.current_user['id'] if self.current_user else None