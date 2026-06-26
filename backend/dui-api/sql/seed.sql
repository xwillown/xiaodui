INSERT INTO users (id, nickname, phone, avatar_url, role)
VALUES
  (1, '小雨滴', '18000000001', '/dui/outputs/kanzhong-standard-mobile-suite/images/avatar-1.jpg', 'captain')
ON DUPLICATE KEY UPDATE
  nickname = VALUES(nickname),
  phone = VALUES(phone),
  avatar_url = VALUES(avatar_url),
  role = VALUES(role);

INSERT INTO teams (id, name, slogan, leader_user_id, bonus_pool, monthly_product_limit, member_count, active_count, ranking, is_pinned)
VALUES
  (1, '小凤小队', '一起推荐好物，认真反馈拿认可', 1, 5000, 10, 128, 128, 12, 1),
  (2, '娜姐小队', '分享真实体验，选出值得买的好物', 1, 4200, 10, 142, 142, 18, 0),
  (3, '红姐小队', '认真种草，把好产品推荐给更多人', 1, 3500, 10, 98, 98, 24, 0),
  (4, '金哥小队', '一起发现靠谱好物', 1, 4500, 10, 96, 96, 16, 0),
  (5, '胖阿姨小队', '认真选品，把家用好物讲明白', 1, 3800, 10, 110, 110, 21, 0),
  (6, '周阿姨小队', '家常体验真实说，靠谱好物一起挑', 1, 3600, 10, 85, 85, 26, 0),
  (7, '徐红小队', '把细节讲清楚，让选择更安心', 1, 3300, 10, 76, 76, 31, 0),
  (8, '冷眉小队', '少踩坑，多发现值得买的东西', 1, 3200, 10, 64, 64, 35, 0)
ON DUPLICATE KEY UPDATE
  name = VALUES(name),
  slogan = VALUES(slogan),
  leader_user_id = VALUES(leader_user_id),
  bonus_pool = VALUES(bonus_pool),
  monthly_product_limit = VALUES(monthly_product_limit),
  member_count = VALUES(member_count),
  active_count = VALUES(active_count),
  ranking = VALUES(ranking),
  is_pinned = VALUES(is_pinned);

INSERT INTO team_members (user_id, team_id, role, contribution, ranking, active_products, pinned)
VALUES
  (1, 1, 'leader', 128, 12, 6, 1),
  (1, 2, 'leader', 96, 18, 5, 0),
  (1, 3, 'member', 62, 24, 6, 0)
ON DUPLICATE KEY UPDATE
  role = VALUES(role),
  contribution = VALUES(contribution),
  ranking = VALUES(ranking),
  active_products = VALUES(active_products),
  pinned = VALUES(pinned);

INSERT INTO products (id, name, subtitle, image_url, status, bonus_pool, participants, want_count, feedback_count, current_team_id)
VALUES
  (1, '氨基酸柔顺洗发水套装', '温和清洁 · 柔顺蓬松不毛躁', '/dui/outputs/kanzhong-standard-mobile-suite/product-assets/product-main.png', 'collecting', 1000, 236, 128, 42, 1),
  (2, '养生壶 1.5L', '办公室也能轻松煮茶', '/dui/outputs/kanzhong-standard-mobile-suite/team-assets/product-kettle.png', 'price_voting', 800, 189, 88, 21, 1),
  (3, '保湿修护面霜', '干皮敏感肌可用', '/dui/outputs/kanzhong-standard-mobile-suite/team-assets/product-cream.png', 'live_preview', 600, 132, 76, 18, 1)
ON DUPLICATE KEY UPDATE
  name = VALUES(name),
  subtitle = VALUES(subtitle),
  image_url = VALUES(image_url),
  status = VALUES(status),
  bonus_pool = VALUES(bonus_pool),
  participants = VALUES(participants),
  want_count = VALUES(want_count),
  feedback_count = VALUES(feedback_count),
  current_team_id = VALUES(current_team_id);

INSERT INTO addresses (id, user_id, receiver_name, phone, province, city, district, detail, poi_name, longitude, latitude, label, is_default)
VALUES
  (1, 1, '徐先生', '18028791588', '广东省', '深圳市', '宝安区', '创科路 1 号看中小队体验点', '深圳市宝安区人民政府', 113.8975800, 22.5658200, '家', 1)
ON DUPLICATE KEY UPDATE
  receiver_name = VALUES(receiver_name),
  phone = VALUES(phone),
  province = VALUES(province),
  city = VALUES(city),
  district = VALUES(district),
  detail = VALUES(detail),
  poi_name = VALUES(poi_name),
  longitude = VALUES(longitude),
  latitude = VALUES(latitude),
  label = VALUES(label),
  is_default = VALUES(is_default);

INSERT INTO souvenirs (id, team_id, name, image_url, quota_total, quota_left, description)
VALUES
  (1, 1, '小凤暖心纪念杯', '/dui/outputs/kanzhong-standard-mobile-suite/souvenir-claim-assets/cup.png', 30, 12, '完成真实反馈，领取专属纪念品')
ON DUPLICATE KEY UPDATE
  team_id = VALUES(team_id),
  name = VALUES(name),
  image_url = VALUES(image_url),
  quota_total = VALUES(quota_total),
  quota_left = VALUES(quota_left),
  description = VALUES(description);

INSERT INTO certificates (id, user_id, team_id, title, description, progress, required_count, status)
VALUES
  (1, 1, 1, '真实体验官证书', '完成 3 条真实反馈后获得', 1, 3, 'progressing'),
  (2, 1, 1, '小队贡献之星', '本月贡献进入小队前 20 名', 1, 1, 'unlocked')
ON DUPLICATE KEY UPDATE
  title = VALUES(title),
  description = VALUES(description),
  progress = VALUES(progress),
  required_count = VALUES(required_count),
  status = VALUES(status);

INSERT INTO messages (id, user_id, title, content, type, is_read)
VALUES
  (1, 1, '欢迎加入看中小队', '你可以加入多个小队，提交真实反馈后获得贡献值。', 'notice', 0),
  (2, 1, '纪念品领取提醒', '完成真实反馈和实拍上传后，可以申请本月小队纪念品。', 'souvenir', 0)
ON DUPLICATE KEY UPDATE
  title = VALUES(title),
  content = VALUES(content),
  type = VALUES(type);
