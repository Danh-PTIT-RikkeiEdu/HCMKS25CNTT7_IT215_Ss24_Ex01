from roles import ADMIN, HR, STAFF

ROUTE_PERMISSIONS = {
    "/api/v1/salary/modify": [ADMIN, HR],
    "/api/v1/system/settings": [ADMIN],
    "/api/v1/profile": [ADMIN, HR, STAFF],
}
