Little Lemon API – Test Paths

Static HTML:
  GET /

Menu (public):
  GET /api/menu/
  POST /api/menu/           (JSON: {"title":"Pasta","price":"12.50","inventory":10})

Auth & Registration:
  POST /api/auth/users/
  POST /api/auth/jwt/create/
  POST /api/auth/jwt/refresh/

Bookings (JWT required):
  GET    /api/bookings/
  POST   /api/bookings/
  GET    /api/bookings/{id}/
  PUT    /api/bookings/{id}/
  DELETE /api/bookings/{id}/
