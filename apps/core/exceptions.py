# backend/apps/core/exceptions.py

from rest_framework.exceptions import NotAuthenticated, APIException, ValidationError
from rest_framework.views import exception_handler
from .api_errors import error_details
from .authentication import CsrfFailed


class RevisionConflict(APIException):
    status_code = 409
    default_detail = 'تغيرت البيانات. حدّث النسخة وقارن تعديلاتك قبل الحفظ.'
    default_code = 'revision_conflict'


def _validation_messages(errors, path=''):
    if isinstance(errors, dict):
        for field, value in errors.items():
            field_path = f'{path}.{field}' if path else field
            yield from _validation_messages(value, field_path)
    elif isinstance(errors, (list, tuple)):
        for index, value in enumerate(errors):
            item_path = f'{path}[{index + 1}]' if isinstance(value, (dict, list, tuple)) else path
            yield from _validation_messages(value, item_path)
    elif errors is not None:
        message = str(errors).strip()
        if message:
            yield f'{path}: {message}' if path else message


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if response is not None:
        # ── Unauthenticated 403 → 401 upgrade ──────────────────────
        #
        # DRF can emit 403, not 401, for "no valid session":
        # `APIView.handle_exception` downgrades every
        #      `NotAuthenticated` to 403 when the first configured
        #      authentication class has no `WWW-Authenticate` header.
        #      `SessionAuthentication` returns None from
        #      `authenticate_header()`, so the downgrade always fires.
        #
        # The SPA needs to distinguish "session is gone, send the user
        # to /login" from "session is fine, capability is missing,
        # show an error". With both cases arriving as 403 the client
        # cannot act on the difference, so an expired session leaves
        # the user on a page that silently fails every request.
        #
        # Match the exception type rather than inferring authentication
        # failure from an anonymous request. In particular, CSRF
        # failures are PermissionDenied and must remain 403.
        if isinstance(exc, NotAuthenticated) and response.status_code == 403:
            response.status_code = 401

        # ── Envelope reshaping ────────────────────────────────────
        #
        # Unchanged from the previous version. Every DRF error —
        # whether it came from serializer validation, a permission
        # class, or an exception raised inside a view — is normalised
        # into the same `{code, message, details}` shape the SPA
        # reads.
        #
        # `response.status_code` is read AFTER the 403→401 upgrade
        # above, so the `code` field in the body matches the HTTP
        # status line. The previous version read it before any
        # modification, which is the same value in every case except
        # the new upgrade path.
        if isinstance(exc, ValidationError):
            fields = response.data if isinstance(response.data, dict) else {'non_field_errors': response.data}
            details = {}
            for field, errors in fields.items():
                messages = list(dict.fromkeys(_validation_messages(errors)))
                if messages:
                    details[field] = '; '.join(messages)
            # A field named reason is still user validation, even if its message is uppercase.
            if 'reason' in details:
                details['non_field_errors'] = '; '.join(filter(None, (
                    details.get('non_field_errors'), details.pop('reason'),
                )))
            response.data = {
                'code': response.status_code,
                'message': next(iter(details.values()), 'طلب غير صحيح'),
                'details': details,
            }
        elif isinstance(response.data, dict):
            if 'detail' in response.data:
                message = str(response.data['detail'])
                details = response.data
            else:
                message = 'طلب غير صحيح'
                details = {}
                for field, errors in response.data.items():
                    if isinstance(errors, list):
                        details[field] = '; '.join(str(e) for e in errors)
                    else:
                        details[field] = str(errors)
                if details:
                    first_key = next(iter(details))
                    message = details[first_key]
            response.data = {
                'code': response.status_code,
                'message': message,
                'details': details,
            }
        else:
            response.data = {
                'code': response.status_code,
                'message': str(response.data),
                'details': None,
            }

        reason = ('CSRF_FAILED' if isinstance(exc, CsrfFailed) else
                  'REVISION_CONFLICT' if isinstance(exc, RevisionConflict) else None)
        response.data['details'] = error_details(
            response.data.get('details'), response.status_code, reason)

    return response
