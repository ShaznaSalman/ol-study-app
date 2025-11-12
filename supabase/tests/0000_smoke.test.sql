-- Smoke test: proves the pgTAP harness runs in CI. Real tests arrive with stage 2.
begin;
select plan(1);
select ok(true, 'pgTAP harness runs');
select * from finish();
rollback;
