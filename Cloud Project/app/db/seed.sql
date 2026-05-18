INSERT INTO users (email, password_hash, role)
VALUES
  ('student@example.com', 'TEMP', 'student'),
  ('lecturer@example.com', 'TEMP', 'lecturer'),
  ('admin@example.com', 'TEMP', 'admin')
ON CONFLICT (email) DO NOTHING;