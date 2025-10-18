-- Development seed: LOCAL USE ONLY (loaded by `supabase db reset`, never run against production).
-- One curriculum, subject, grade and chapter with 5 MCQs and keys, plus three test users.
-- Test logins (password for all: devpassword123):
--   student@dev.test (handle STUD1)   teacher@dev.test (handle TEAC1)   admin@dev.test (handle ADMN1)

insert into public.curricula (id, name) values ('SL_OL', 'Sri Lanka G.C.E. Ordinary Level');
insert into public.subjects (id, curriculum_id, code, name) values ('SL_OL.SCI', 'SL_OL', 'SCI', 'Science');
insert into public.grades (id, subject_id, label, syllabus_version) values ('SL_OL.SCI.G10', 'SL_OL.SCI', 'Grade 10', '2016');
insert into public.chapters (id, grade_id, number, title, part, strands, summary, published)
values ('SL_OL.SCI.G10.C01', 'SL_OL.SCI.G10', 1, 'Chemical Basis of Life', 'Part I', 'Biology',
        'Elements and biomolecules of living matter.', true);

insert into public.topics (chapter_id, title, position) values ('SL_OL.SCI.G10.C01', 'Biomolecules', 1);

insert into public.questions (id, chapter_id, topic_id, kind, difficulty)
select q.id, 'SL_OL.SCI.G10.C01', t.id, 'mcq', q.diff
from (values ('SL_OL.SCI.G10.C01.Q001', 1), ('SL_OL.SCI.G10.C01.Q002', 1), ('SL_OL.SCI.G10.C01.Q003', 2),
             ('SL_OL.SCI.G10.C01.Q004', 2), ('SL_OL.SCI.G10.C01.Q005', 3)) as q(id, diff)
cross join public.topics t where t.chapter_id = 'SL_OL.SCI.G10.C01' and t.title = 'Biomolecules';

insert into public.question_texts (question_id, medium, stem, options, explanation) values
 ('SL_OL.SCI.G10.C01.Q001', 'en', 'About how many elements are found in the living body?',
  '["About 15", "About 25", "About 40", "About 92"]', 'Of the 92 natural elements, about 25 are found in living things.'),
 ('SL_OL.SCI.G10.C01.Q002', 'en', 'Which four elements are most common in living matter?',
  '["C, H, O, S", "C, H, O, N", "C, N, P, S", "H, O, Na, Cl"]', 'Carbon, hydrogen, oxygen and nitrogen make up about 96% of the body.'),
 ('SL_OL.SCI.G10.C01.Q003', 'en', 'The building units of proteins are',
  '["monosaccharides", "fatty acids", "amino acids", "nucleotides"]', 'Proteins are polymers of about 20 kinds of amino acids.'),
 ('SL_OL.SCI.G10.C01.Q004', 'en', 'Which test shows the presence of starch?',
  '["Iodine turns blue-black", "Benedict''s gives brick red", "Biuret turns violet", "Sudan III turns red"]', 'Iodine solution gives a blue-black colour with starch.'),
 ('SL_OL.SCI.G10.C01.Q005', 'en', 'The end product when amylase acts on starch is',
  '["glucose", "sucrose", "glycogen", "maltose"]', 'Amylase breaks starch down to maltose, a disaccharide.');

insert into public.answer_keys (question_id, correct_index) values
 ('SL_OL.SCI.G10.C01.Q001', 1), ('SL_OL.SCI.G10.C01.Q002', 1), ('SL_OL.SCI.G10.C01.Q003', 2),
 ('SL_OL.SCI.G10.C01.Q004', 0), ('SL_OL.SCI.G10.C01.Q005', 3);

-- Test users. The on_auth_user_created trigger creates their profiles; roles and handles are set after.
insert into auth.users (instance_id, id, aud, role, email, encrypted_password, email_confirmed_at,
                        raw_app_meta_data, raw_user_meta_data, created_at, updated_at,
                        confirmation_token, email_change, email_change_token_new, recovery_token)
select '00000000-0000-0000-0000-000000000000', u.id, 'authenticated', 'authenticated', u.email,
       extensions.crypt('devpassword123', extensions.gen_salt('bf')), now(),
       '{"provider":"email","providers":["email"]}', '{}', now(), now(), '', '', '', ''
from (values ('11111111-1111-1111-1111-111111111111'::uuid, 'student@dev.test'),
             ('22222222-2222-2222-2222-222222222222'::uuid, 'teacher@dev.test'),
             ('33333333-3333-3333-3333-333333333333'::uuid, 'admin@dev.test')) as u(id, email);

insert into auth.identities (id, user_id, provider_id, identity_data, provider, last_sign_in_at, created_at, updated_at)
select gen_random_uuid(), u.id, u.id::text, jsonb_build_object('sub', u.id::text, 'email', u.email),
       'email', now(), now(), now()
from auth.users u where u.email like '%@dev.test';

update public.profiles set handle = 'STUD1', grade_id = 'SL_OL.SCI.G10', exam_year = 2027
 where user_id = '11111111-1111-1111-1111-111111111111';
update public.profiles set handle = 'TEAC1', role = 'teacher'
 where user_id = '22222222-2222-2222-2222-222222222222';
update public.profiles set handle = 'ADMN1', role = 'admin'
 where user_id = '33333333-3333-3333-3333-333333333333';

-- The test users have finished onboarding, so they land on the home screen.
update public.profiles set onboarded_at = now(), subject_ids = '{SL_OL.SCI}', medium = 'en'
 where user_id in ('11111111-1111-1111-1111-111111111111', '22222222-2222-2222-2222-222222222222',
                   '33333333-3333-3333-3333-333333333333');
