INSERT INTO users (email, password_hash, role)
VALUES
  ('student@example.com', crypt('student123', gen_salt('bf')), 'student'),
  ('lecturer@example.com', crypt('lecturer123', gen_salt('bf')), 'lecturer'),
  ('admin@example.com', crypt('admin123', gen_salt('bf')), 'admin')
ON CONFLICT (email) DO NOTHING;