from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model


class EmailBackend(ModelBackend):
    """
    Authenticate users by email.

    The backend also accepts `username` as a fallback so Django's built-in
    admin login still works cleanly with this project.
    """

    def authenticate(self, request, email=None, password=None, **kwargs):
        UserModel = get_user_model()
        identifier = email or kwargs.get('username')

        if identifier is None or password is None:
            return None

        try:
            user = UserModel.objects.get(email__iexact=identifier)
        except UserModel.DoesNotExist:
            return None

        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
