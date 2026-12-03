from django.contrib.auth.hashers import make_password
from django.db import IntegrityError
from django.utils import timezone

from kislapProj.db import endpoint, fail_duplicate, fetch_one, fetch_value
from kislapProj.validators import fail

from .. import sql
from ..messages import EMAIL_TAKEN, USERNAME_TAKEN
from ..validators import clean_email, clean_new_password, clean_username


@endpoint()
def create_owner(data):
    username = clean_username(data.get("username"))
    email = clean_email(data.get("email_address"))
    password = clean_new_password(data.get("password"))

    username_taken = fetch_value(sql.USERNAME_EXISTS, [username])
    email_taken = fetch_value(sql.EMAIL_EXISTS, [email])

    if username_taken:
        fail(USERNAME_TAKEN)
    if email_taken:
        fail(EMAIL_TAKEN)

    try:
        user = fetch_one(sql.INSERT_ACCOUNT, [username, email, make_password(password), timezone.now()])
    except IntegrityError as error:
        fail_duplicate(error, {
            "account_username_unique": USERNAME_TAKEN,
            "account_email_unique": EMAIL_TAKEN,
        })

    return {"user": user}
