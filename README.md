# Student Authentication Project

This project is a teaching-focused Django authentication example built with:

- Django 6.x
- SQLite
- A custom user model based on `AbstractUser`
- Email-based login
- Class-based views
- Bootstrap 5 UI

## Project Goal

The main goal is to show students how to replace Django's default username-based authentication with an email-based custom user model while still keeping Django's built-in auth strengths.

## Why `AbstractUser`?

`AbstractUser` is the best starting point when you want:

- Django's built-in authentication fields and permissions
- A familiar user model structure
- A few extra custom fields
- Less code than `AbstractBaseUser`

It already gives us:

- `username`
- `first_name`
- `last_name`
- `email`
- `password`
- `is_staff`
- `is_active`
- `is_superuser`
- `date_joined`
- Groups and permissions

In this project we remove `username` and use `email` as the login field.

## AbstractUser vs AbstractBaseUser vs Default User

### Default User Model

This is Django's built-in `auth.User`.

Use it when:

- You do not need any custom user fields
- You are building a small project or prototype

Limitations:

- It is difficult to replace later
- It uses the username field by default

### `AbstractUser`

Use it when:

- You want email login
- You want extra profile fields
- You still want Django's built-in auth behavior

This is the recommended option for most custom auth projects.

### `AbstractBaseUser`

Use it when:

- You need a fully custom authentication model
- You want complete control over fields and authentication behavior

This is powerful but requires much more code:

- Custom manager
- Custom admin setup
- Custom authentication form/backend logic
- More responsibility for permissions and validation

For teaching and most real-world projects, `AbstractUser` is simpler and safer.

## Custom User Fields

The custom user model includes:

- `first_name`
- `last_name`
- `email`
- `mobile_number`
- `profile_image`
- `date_of_birth`
- `gender`
- `address`
- `city`
- `state`
- `country`
- `bio`
- `is_verified`
- `created_at`
- `updated_at`

`is_staff` and `is_active` are inherited from `AbstractUser`.

## User Manager

The custom `UserManager` has two important methods:

- `create_user()`
- `create_superuser()`

### Why `set_password()`?

Never store a plain password in the database.

`set_password()`:

- hashes the password
- stores it safely
- makes Django authentication work correctly

If you assign `password="12345"` directly, Django will not hash it and the account will be insecure.

## Email Authentication

The project uses a custom authentication backend so users can log in with email instead of username.

Important functions:

- `authenticate()`: checks credentials and returns a user
- `login()`: stores the user's ID in the session
- `logout()`: clears the session
- `request.user`: current user object
- `AnonymousUser`: anonymous placeholder when nobody is logged in

## Class-Based Views Used

- `HomeView`
- `RegisterView`
- `LoginView`
- `LogoutView`
- `ProfileView`
- `ProfileUpdateView`
- `PasswordChangeView`
- `PasswordChangeDoneView`
- `ForgotPasswordView`
- `ForgotPasswordDoneView`
- `PasswordResetConfirmView`
- `PasswordResetCompleteView`

Useful CBV methods:

- `dispatch()`: decides how to route the request
- `get()`: handles GET requests
- `post()`: handles POST requests
- `form_valid()`: runs when a form is valid
- `form_invalid()`: runs when a form has errors
- `get_context_data()`: adds template context

## Forms

The project includes:

- `SignupForm`
- `LoginForm`
- `UpdateProfileForm`
- `CustomPasswordChangeForm`
- `ForgotPasswordForm`
- `PasswordResetForm`

The forms remove help text, add placeholders, and use Bootstrap styling for a cleaner UI.

## Setup

1. Install dependencies.
2. Run migrations.
3. Create a superuser.
4. Start the server.

Example:

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Notes for Students

- Put `AUTH_USER_MODEL = 'accounts.User'` in settings before the first migration.
- Use `email` for login and keep it unique.
- Always hash passwords with `set_password()`.
- Keep authentication logic in views, forms, and backends separate so the code stays easy to teach and maintain.
- Password reset emails are printed to the console in development with Django's console email backend.
