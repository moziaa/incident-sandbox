"""Original fictional outage investigation. No network or infrastructure access."""
import argparse
import json

EVIDENCE = {
    'deploy': ('09:00', 'Release 42 enabled inventory checks on every checkout request.'),
    'traffic': ('09:05', 'Requests per second unchanged; checkout p95 rose from 180 ms to 4 s.'),
    'database': ('09:06', 'Database CPU 21%; query latency unchanged. No connection saturation.'),
    'trace': ('09:07', 'Slow traces spend 3.7 s waiting for inventory; fast traces use cached inventory.'),
    'dependency': ('09:08', 'Inventory reports throttling. Retry count rose from 1 to 8 per request.'),
    'canary': ('09:10', 'Disabling the inventory-check flag on a canary restores checkout latency.'),
}
CAUSES = {'database': 'Database saturation', 'retries': 'Inventory retry amplification', 'traffic': 'Traffic surge'}
ACTIONS = {'restart': 'Restart every database', 'flag': 'Disable the inventory-check flag, then verify checkout and inventory metrics', 'scale': 'Double checkout workers'}


KEY_EVIDENCE = {'trace', 'dependency', 'canary'}


def timeline(evidence):
    """Show only already collected clues, sorted by timestamp and ID."""
    selected = set(evidence)
    if not selected <= EVIDENCE.keys():
        raise ValueError('Unknown evidence')
    if not selected:
        return 'No evidence collected. Use list, then inspect <id>.'
    ordered = sorted(selected, key=lambda key: (EVIDENCE[key][0], key))
    return '\n'.join(f'{EVIDENCE[key][0]} | {key} | {EVIDENCE[key][1]}' for key in ordered)


def assess(evidence, cause, action):
    """Grade this authored scenario; never execute the selected mitigation."""
    selected = set(evidence)
    if not selected <= EVIDENCE.keys() or cause not in CAUSES or action not in ACTIONS:
        raise ValueError('Unknown evidence, cause, or action')
    supported = KEY_EVIDENCE <= selected
    return {
        'cause_correct': cause == 'retries',
        'mitigation_correct': action == 'flag',
        'key_evidence_reviewed': supported,
        'evidence_reviewed': sorted(selected),
        'key_evidence_missed': sorted(KEY_EVIDENCE - selected),
        'explanation': 'In this fictional scenario, the new inventory check amplifies retries against a throttled dependency. The canary supports disabling that flag. Low database load and unchanged traffic weaken the alternative explanations.',
        'follow_up': ['Verify recovery in checkout latency, errors and inventory throttling.', 'Bound retries and add backoff; test dependency throttling before rollout.', 'Document impact, uncertainty and a rollback plan.'],
        'reflection': 'What evidence would make you revise your diagnosis? What customer impact remains unknown?',
    }


def play(read=input, write=print):
    write('INCIDENT SANDBOX | Fictional checkout outage\n09:05: Checkout latency alert. Investigate before choosing a mitigation.\nCommands: list, inspect <id>, timeline, solve, quit. No actions affect real systems.')
    seen = set()
    while True:
        try:
            command = read('incident> ').strip().lower()
        except (EOFError, KeyboardInterrupt):
            write('\nSession ended. Nothing saved.')
            return
        if command == 'quit':
            return
        if command == 'list':
            write('Evidence: ' + ', '.join(EVIDENCE))
        elif command == 'timeline':
            write(timeline(seen))
        elif command.startswith('inspect '):
            key = command[8:].strip()
            if key in EVIDENCE:
                seen.add(key)
                write(' | '.join(EVIDENCE[key]))
            else:
                write('Unknown evidence. Use list.')
        elif command == 'solve':
            try:
                write('Causes: ' + json.dumps(CAUSES))
                cause = read('cause id> ').strip().lower()
                write('Mitigations: ' + json.dumps(ACTIONS))
                action = read('action id> ').strip().lower()
                result = assess(seen, cause, action)
            except ValueError as exc:
                write(str(exc))
                continue
            except (EOFError, KeyboardInterrupt):
                write('\nSession ended. Nothing saved.')
                return
            write(json.dumps(result, indent=2))
            return
        else:
            write('Use list, inspect <id>, timeline, solve, or quit.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--brief', action='store_true', help='Print the spoiler-free case briefing and exit')
    args = parser.parse_args()
    if args.brief:
        print('Fictional case: checkout latency rose after release 42. Investigate deploy, traffic, database, trace, dependency and canary evidence. Run without --brief to play.')
    else:
        play()


if __name__ == '__main__':
    main()
