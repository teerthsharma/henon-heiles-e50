"""Cross-check two local integrator runs or merge matching one-arc logs.

This is a diagnostic. Only the full integrators prove that the numerical
intervals enclose the indicated trajectories. Matching hashes identify the
input points, not the correctness or authenticity of a cache.
"""
import argparse
import json
from pathlib import Path
import bridge as B
import variational as V
from validated import check, A, ctx
from one_arc import inputs

def rows(data, sums, n):
    check(data['sha256'] == sums, 'wrong input revisions')
    enc = data['enclosures']
    check(len(enc) == n, 'wrong number of returns')
    check(all(len(row) == 8 and all(A(x).is_finite() for x in row) for row in enc),
          'invalid enclosure')
    return enc

def join(halves, paths, sums, variation):
    legs = []
    for sign, half, path, sha in zip((-1, 1), halves, paths, sums, strict=True):
        check(half['sign'] == sign and half['variation'] is variation and
              half['bits'] == ctx.prec, 'inconsistent run parameters')
        legs.append(rows(half, [sums[0], sha], len(path['path'])+1))
    left, right = legs
    check(left[:2] == right[:2], 'different anchor results')
    return dict(sha256=sums, enclosures=left+right[2:])

def compare(first, second, sums, n):
    x = rows(first, sums, n)
    y = rows(second, sums, n)
    for j, (a, b) in enumerate(zip(x, y)):
        for k, (u, v) in enumerate(zip(a, b)):
            check(A(u).overlaps(A(v)), f'disjoint enclosure at row {j}, field {k}')
    return 8*n

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('directory', type=Path)
    parser.add_argument('files', nargs=2, type=Path)
    parser.add_argument('--denominator', type=int, default=25, choices=[25,50])
    parser.add_argument('--join', type=Path, help='join one-arc logs into this file')
    parser.add_argument('--variation', action='store_true', help='join variational runs')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    method = V if args.variation else B
    method.configure(args.denominator)
    base, neg, _ = inputs(args.directory, -1, args.denominator)
    _, pos, sums = inputs(args.directory, 1, args.denominator)
    paths = [neg, pos]
    mirror = [base[0], base[1].lstrip('-')]
    check(B.reflect(B.getpoint(base)) == B.getpoint(mirror), 'anchor reflection')
    data = [json.loads(p.read_text()) for p in args.files]
    if args.join is None:
        check(not args.variation and args.report is None, 'join options require --join')
        ctx.prec = 800
        n = sum(len(o['path']) for o in paths)
        print('overlapping scalar intervals', compare(*data, sums, n))
        return
    result = join(data, paths, sums, args.variation)
    args.join.write_text(json.dumps(result)+'\n')
    report = B.evaluate_certificate(paths, sums, result['enclosures'], False)
    if args.variation:
        report.update(bits=ctx.prec,order=V.N,time_step='3/32',method='direct variational equation')
    if args.report:
        args.report.write_text(json.dumps(report,indent=2)+'\n')
    print('geometry replayed from two caches', report['markers'])

if __name__=='__main__':
    main()
