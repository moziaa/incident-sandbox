import unittest
from incident import assess, play, EVIDENCE

class InvestigationTests(unittest.TestCase):
    def test_correct_answer_without_evidence_is_not_supported(self):
        r = assess([], 'retries', 'flag')
        self.assertTrue(r['cause_correct'])
        self.assertFalse(r['key_evidence_reviewed'])

    def test_evidence_does_not_make_wrong_answer_correct(self):
        r = assess(EVIDENCE, 'database', 'restart')
        self.assertTrue(r['key_evidence_reviewed'])
        self.assertFalse(r['cause_correct'])
        self.assertFalse(r['mitigation_correct'])

    def test_invalid_identifiers(self):
        for args in [(['fake'],'retries','flag'), ([], 'fake','flag'), ([], 'retries','fake')]:
            with self.assertRaises(ValueError): assess(*args)

    def test_full_session(self):
        commands = iter(['inspect trace','inspect dependency','inspect canary','solve','retries','flag'])
        output = []
        play(lambda _: next(commands), output.append)
        self.assertIn('"key_evidence_reviewed": true', output[-1])
        self.assertIn('"mitigation_correct": true', output[-1])

    def test_invalid_answer_can_be_retried(self):
        commands = iter(['solve','bad','flag','quit'])
        output = []
        play(lambda _: next(commands), output.append)
        self.assertIn('Unknown evidence, cause, or action', output)

    def test_eof_during_solution(self):
        commands = iter(['solve'])
        def read(_):
            try: return next(commands)
            except StopIteration: raise EOFError
        output = []
        play(read, output.append)
        self.assertIn('Nothing saved.', output[-1])

if __name__ == '__main__': unittest.main()
