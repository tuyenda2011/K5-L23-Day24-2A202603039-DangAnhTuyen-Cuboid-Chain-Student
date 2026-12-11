"""An explicit presentation exception must not hide other missing evidence."""
import csv
from pathlib import Path
import tempfile
import unittest

from labkit.__main__ import (check_submission, FINAL, ROUND_1, ROUND_2,
                            ROUND_1_SNAPSHOTS, ROUND_2_SNAPSHOTS, ROOT)


class SubmissionScopeTest(unittest.TestCase):
    def test_skip_presentation_still_requires_gold(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            (out / 'snapshots').mkdir()
            for name in set(FINAL + ROUND_1 + ROUND_2 + ('decision.md',)) - {'present.pdf', 'gold_report.md'}:
                (out / name).write_text('Fixture evidence\n', encoding='utf-8')
            for name, source in [('audit_log_r1.csv', 'templates/audit_log_r1.csv'),
                                 ('audit_log_r2.csv', 'templates/audit_log_r2.csv'),
                                 ('qc5.csv', 'docs/qc5.csv'), ('qc5-frames.csv', 'docs/qc5-frames.csv'),
                                 ('cr_form.csv', 'templates/cr_form.csv')]:
                (out / name).write_bytes((ROOT / source).read_bytes())
            for rnd in (1, 2):
                schedule = out / ('schedule.csv' if rnd == 1 else 'schedule_r2.csv')
                with schedule.open('w', encoding='utf-8', newline='') as handle:
                    writer = csv.writer(handle)
                    writer.writerow(['lat', 'frames', 'T', 'K1', 'K2'])
                    for i in range(3):
                        names = [f'Person {(i+j)%3}' for j in range(3)]
                        if rnd == 2:
                            names[1], names[2] = names[2], names[1]
                        frames = [f's{i+1:02d}f{j:02d}' for j in range(6)]
                        writer.writerow([f'L{i+1}', ' '.join(frames), *names])
                        patterns = ROUND_1_SNAPSHOTS if rnd == 1 else ROUND_2_SNAPSHOTS
                        for pattern in patterns:
                            with (out / 'snapshots' / pattern.format(part=f'L{i+1}')).open('w', newline='') as snapshot:
                                rows = csv.writer(snapshot)
                                rows.writerow('frame,id,class,x,y,z,l,w,h,yaw,occluded'.split(','))
                                for frame in frames:
                                    rows.writerow([frame, 1, 'Car', 10, 0, -1, 4, 2, 1.5, 0, 0])
            strict = check_submission(out, 'submit')
            scoped = check_submission(out, 'submit', skip_presentation=True)
            self.assertEqual(set(strict), {'thiếu hoặc trống present.pdf', 'thiếu hoặc trống gold_report.md'})
            self.assertEqual(scoped, ['thiếu hoặc trống gold_report.md'])
            (out / 'gold_report.md').write_text('Coach result pending; no score asserted.\n')
            self.assertEqual(check_submission(out, 'submit', skip_presentation=True), [])


if __name__ == '__main__':
    unittest.main()
