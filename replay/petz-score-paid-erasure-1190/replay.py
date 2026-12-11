#!/usr/bin/env python3
"""Read-only pin/prefix/capacity checks, exact sharp-ratio algebra, small physical replays.

Run: python3 -B replay.py > replay-output.json
Portable mathematics only: python3 -B replay.py --math-only
No builds, intake, Git writes, network, external posts or formal verification.
The all-size mathematical arguments are in append.txt; finite replays corroborate.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parent
PIN = "aca843a789e4e279346b38c349f39ba24a06f3fd"
SOURCE_ID = "ordinary-petz-marginal-noise-and-boundary-testing-continuation-xxii"
BASE = "docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING"
SOURCE_PATH = BASE + "_CONTINUATION_XXII.md"
ANCHOR = "## 追加锚（本行以下为增补区）\n".encode()
INPUTS = [
    "petz-score-witness-budget/proof.txt",
    "petz-score-witness-budget/source-evidence.json",
    "petz-score-witness-budget/replay.py",
    "petz-score-witness-budget/replay-output.json",
    "petz-score-witness-budget-audit/audit.txt",
    "petz-score-witness-budget-audit/checks.py",
    "petz-score-witness-budget-audit/checks-output.json",
    "petz-coherent-paid-erasure/proof.txt",
    "petz-coherent-paid-erasure/sharp-ratio.txt",
    "petz-coherent-paid-erasure-audit/audit.txt",
    "petz-coherent-paid-erasure-audit/readiness-brief.txt",
    "petz-coherent-paid-erasure-audit/checks.py",
    "petz-coherent-paid-erasure-audit/checks-output.json",
    "petz-theory-publication/delivery-receipt.json",
]


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def identity(data):
    return dict(bytes=len(data), lines=data.count(b"\n") + int(bool(data) and not data.endswith(b"\n")),
                sha256=hashlib.sha256(data).hexdigest())


def source_checks(repo, inputs_root):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args], env=env)

    commit = git("cat-file", "commit", PIN)
    require(hashlib.sha1(b"commit " + str(len(commit)).encode() + b"\0" + commit).hexdigest() == PIN,
            "immutable commit identity")
    paths = [BASE + x for x in [".md", "_CONTINUATION_IV.md", "_CONTINUATION_VI.md", "_CONTINUATION_XXII.md"]]
    paths += ["AGENTS.md", "skills/theory-volume-template/SKILL.md",
              "skills/theory-volume-template/APPEND.md", "scripts/theory_capacity.py",
              "Meta/Digestion/backfill/" + SOURCE_ID + "/source.toml"]
    blobs, records = {}, []
    for path in paths:
        row = git("ls-tree", PIN, "--", path).decode().strip()
        blob = row.split()[2]
        data = git("cat-file", "blob", blob)
        digest = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        require(digest == blob, "Git blob identity: " + path)
        blobs[path] = data
        records.append(dict(path=path, git_blob_sha1=blob, **identity(data)))
    original_manifest = json.loads((inputs_root / "petz-score-witness-budget/source-evidence.json").read_text())
    require(all(identity(blobs[x["path"]])["sha256"] == x["sha256"]
                for x in original_manifest["sources"]), "four antecedent manuscript hashes")
    meta = blobs[paths[-1]].decode()
    require(f'source_id = "{SOURCE_ID}"' in meta and f'path = "{SOURCE_PATH}"' in meta
            and 'atomizer = "generic-v1"' in meta, "committed source metadata")
    prior = blobs[SOURCE_PATH]
    appendix = (ROOT / "append.txt").read_bytes()
    require(prior.rstrip(b"\n").endswith(ANCHOR.rstrip(b"\n")), "prior final empty heading")
    require(appendix.startswith(b"## 1190. ") and appendix.endswith(ANCHOR), "append heading and final anchor")
    old_numbers = [int(x) for x in re.findall(rb"(?m)^## (\d+)\.", prior)]
    new_numbers = [int(x) for x in re.findall(rb"(?m)^## (\d+)\.", appendix)]
    require(max(old_numbers) == 1189 and new_numbers == [1190, 1191, 1192, 1193], "section numbering")
    # Preserve every byte, including the prior final anchor and its whitespace.
    separator = b"\n"
    candidate = prior + separator + appendix
    require(candidate[:len(prior)] == prior, "prior-byte exact prefix")
    require(candidate[len(prior) + len(separator):] == appendix, "exact appended suffix")
    anchor_start = prior.rfind(ANCHOR)
    require(candidate[:anchor_start] == prior[:anchor_start], "all pre-anchor bytes")
    require(re.search(rb"(?s)\A\s*## 1190\. ", candidate[len(prior):]), "old anchor remains body-free")
    # Same line-count rule and limit as the pinned native checker; no synthetic Git commits.
    require(b"LIMIT = 5000" in blobs["scripts/theory_capacity.py"], "pinned capacity policy")
    require(identity(candidate)["lines"] <= 5000, "combined volume capacity")
    inputs = [dict(path=x, **identity((inputs_root / x).read_bytes())) for x in INPUTS]
    by_path = {x["path"]: x for x in inputs}
    require(by_path[INPUTS[0]]["sha256"] == "12c97a343f13e94de9c7a0c24ca964f50126b960a715766f87e8f055bfb31ad0",
            "approved tracial proof bytes")
    require(by_path["petz-coherent-paid-erasure/proof.txt"]["sha256"] ==
            "5a4682ec5fb0c0bded8270bce57205459630191a69de1d38d53eff19c9abdb94", "approved coherent proof bytes")
    receipt = json.loads((inputs_root / INPUTS[-1]).read_text())
    request = receipt["request"]
    require(request["repository"] == "the-omega-institute/trureturing-requests" and request["number"] == 1751,
            "exact Requests target from Petz publication antecedent")
    envelope_path = ROOT / "publication-envelope.json"
    if envelope_path.exists():
        saved = json.loads(envelope_path.read_text())
        require(saved["source"]["pin"] == PIN and saved["append"] == identity(appendix), "saved append identity")
        require(saved["source"]["prior"] == identity(prior) and saved["source"]["combined"] == identity(candidate),
                "saved prior and combined identities")
        require(saved["reviewed_inputs"] == inputs, "reviewed inputs unchanged")
    return dict(pin=PIN, source_id=SOURCE_ID, source_path=SOURCE_PATH, source_blobs=records,
                prior=identity(prior), append=identity(appendix), combined=identity(candidate),
                separator_hex=separator.hex(), sections=new_numbers, capacity_limit=5000,
                capacity_remaining_lines=5000-identity(candidate)["lines"], prior_bytes_preserved=True,
                prior_anchor_still_body_free=True, native_intake_or_atom_comparison_run=False,
                reviewed_inputs=inputs, request_target=dict(repository=request["repository"],
                    number=request["number"], url=request["url"], antecedent_comment_url=request["comment_url"]))


def exact_algebra():
    al, be = s.symbols("alpha beta", positive=True)
    ep, b, d, u, v, a = s.symbols("epsilon b d u v a", real=True)
    g, c = al+be, al-be
    ze = s.diag(1, -1)
    f = s.kronecker_product(s.Matrix([[0, 1], [1, 0]]), ze)
    j = s.diag(al, al, -be, -be)
    root = u*s.eye(4) + v*f
    h = ep*d*f + root*j*root
    expected = s.BlockMatrix([
        [(al*u*u-be*v*v)*s.eye(2), (ep*d+c*u*v)*ze],
        [(ep*d+c*u*v)*ze, (al*v*v-be*u*u)*s.eye(2)]]).as_explicit()
    require(s.simplify(h-expected) == s.zeros(4), "exact 4x4 block multiplication")
    require(f*f == s.eye(4), "centered Hermitian involution")
    require(s.Matrix([[s.trace(f[:2,:2]), s.trace(f[:2,2:])],
                      [s.trace(f[2:,:2]), s.trace(f[2:,2:])]]) == s.zeros(2), "exact partial trace")
    require(s.expand((u*u-v*v)**2-((u*u+v*v)**2-4*u*u*v*v)) == 0, "root constraint identity")
    poly = d*d+c*d*b-al*be*b*b
    spectral_square = g*g*(1-ep*ep*b*b) + 4*ep*ep*(d+c*b/2)**2
    require(s.expand(spectral_square-(g*g+4*ep*ep*poly)) == 0, "exact spectral diameter")
    b_opt = d*c/(2*al*be)
    require(s.simplify(poly.subs(b,b_opt)-g*g*d*d/(4*al*be)) == 0, "exact optimizer value")
    require(s.simplify(s.diff(poly,b).subs(b,b_opt)) == 0 and s.diff(poly,b,2) == -2*al*be,
            "strict concave optimizer")
    norm = s.sqrt(spectral_square)/2
    norm_coefficient = s.simplify(s.diff(norm,ep,2).subs(ep,0)/2)
    require(s.simplify(norm_coefficient-poly/g) == 0, "trace norm Taylor coefficient")
    debit = ((1+ep*a)*s.log((1+ep*a)/(1+ep*b)) +
             (1-ep*a)*s.log((1-ep*a)/(1-ep*b)))/2
    debit_coefficient = s.simplify(s.diff(debit,ep,2).subs(ep,0)/2)
    require(s.simplify(debit_coefficient-(a-b)**2/2) == 0, "entropy Taylor coefficient")
    require(s.simplify(s.diff(debit,ep,3).subs(ep,0)) == 0, "entropy cubic vanishes")
    ratio = s.simplify(norm_coefficient.subs(b,b_opt)/(d*d/2))
    require(s.simplify(ratio-g/(2*al*be)) == 0, "sharp ratio")
    q = s.diag(be/g,al/g)
    p = s.diag((1-al)*be/g,(1+be)*al/g)
    require(s.simplify(s.trace(q)-1) == 0 and s.simplify(s.trace(p)-1) == 0, "actual marginal normalization")
    require(s.simplify(p[0,0]/q[0,0]) == 1-al and s.simplify(p[1,1]/q[1,1]) == 1+be,
            "actual likelihood realization")
    ep32 = s.Rational(1,32)
    reserve = 2-s.Rational(23,2)*ep32-s.Rational(9,4)*ep32**2
    require(reserve == s.Rational(6711,4096) and reserve > s.Rational(4,3)*(1+ep32), "coherent rational reserve")
    require(s.Rational(11,16)/(1-s.Rational(3,2)*ep32) == s.Rational(44,61), "tracial constant")
    require(3-4*s.Rational(44,61) == s.Rational(7,61), "tracial surplus")
    return dict(status="passed", block_size=4, sharp_ratio=str(ratio),
                checks=["exact block multiplication and centered involution", "exact spectral square",
                        "strict quadratic optimization", "norm and entropy Taylor coefficients",
                        "physical full marginal/likelihood realization", "rational finite-amplitude reserves"],
                qualification="Symbolic identities plus the analytic sign/limit arguments in append.txt; no formal kernel proof")


def physical_replays():
    rng = np.random.default_rng(20261212)
    x = np.array([[0,1],[1,0]],complex)
    z = np.diag([1.,-1.]).astype(complex)

    def eigfun(a, f):
        w, v = np.linalg.eigh((a+a.conj().T)/2)
        mask = w > 1e-12
        values = np.zeros_like(w)
        values[mask] = f(w[mask])
        return (v*values)@v.conj().T

    def tn(a):
        return float(np.abs(np.linalg.eigvalsh((a+a.conj().T)/2)).sum())

    def hs2(a):
        return float(np.vdot(a,a).real)

    def rel(a,b):
        return float(np.trace(a@(eigfun(a,np.log)-eigfun(b,np.log))).real)

    def ptr(a,n):
        return np.trace(a.reshape(2,n,2,n),axis1=1,axis2=3)

    def embed(head, tail, r, n):
        out = np.zeros((2*(r+n),)*2,complex)
        ih = [i*(r+n)+j for i in range(2) for j in range(r)]
        it = [i*(r+n)+r+j for i in range(2) for j in range(n)]
        out[np.ix_(ih,ih)] = head
        out[np.ix_(it,it)] = tail
        return out

    def centered(n):
        a = rng.normal(size=(2*n,2*n)) + 1j*rng.normal(size=(2*n,2*n))
        a = (a+a.conj().T)/2
        a -= np.kron(ptr(a,n),np.eye(n)/n)
        return a/max(1.,np.linalg.norm(a,2))

    def close(a,b,label,tol=2e-10):
        require(float(np.linalg.norm(np.asarray(a)-np.asarray(b))) < tol, label)

    rows = []
    for kind,n,style in [("tracial",4,"plain"),("tracial",4,"singular"),
                         ("coherent",2,"plain"),("coherent",3,"correlated"),
                         ("coherent",2,"singular"),("equal",2,"plain"),
                         ("near_equal",2,"correlated")]:
        theta, ep = .1, .01
        if kind == "tracial" and style == "plain":
            pp,qq = np.diag([.25,.75]), np.eye(2)/2
            ep = 1/32
        else:
            pp,qq = np.diag([1/6,5/6]), np.diag([2/3,1/3])
        r = 1 if style == "plain" else 2
        tau = np.ones((1,1)) if r == 1 else np.diag([1.,0.] if style == "singular" else [.6,.4])
        ah,bh = np.kron(pp-theta*np.eye(2)/2,tau),np.kron(qq-theta*np.eye(2)/2,tau)
        if r == 2:
            def rotation(t):
                return np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
            ra,rb = np.kron(rotation(.035),np.eye(r)),np.kron(rotation(-.02),np.eye(r))
            coupling = np.cos(.025)*np.eye(4)+1j*np.sin(.025)*np.kron(x,x)
            ah = coupling@ra@ah@ra.conj().T@coupling.conj().T
            bh = coupling@rb@bh@rb.conj().T@coupling.conj().T
        p,q = ptr(ah,r)+theta*np.eye(2)/2,ptr(bh,r)+theta*np.eye(2)/2
        l = eigfun(q,lambda w:1/np.sqrt(w))@p@eigfun(q,lambda w:1/np.sqrt(w))
        lv,orientation = np.linalg.eigh(l)
        al,be = 1-lv[0],lv[1]-1
        g = al+be
        if kind == "tracial":
            d0 = np.diag([-.75,-.25,.25,.75])
            r0 = eigfun(np.eye(4)-d0@d0,np.sqrt)
            c4 = np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
            a = np.block([[d0,r0@c4],[c4.T@r0,-c4.T@d0@c4]])
            b = np.zeros_like(a)
            require(al>=.25 and be>=.25 and g>=1-1e-12, "tracial actual likelihood")
        elif kind == "coherent" and style == "plain":
            a,b = np.kron(z,z),np.kron(x,z)
        else:
            b = centered(n)
            a = b.copy() if kind == "equal" else ((1-1e-4)*b+1e-4*centered(n) if kind == "near_equal" else centered(n))
        u,ss = np.eye(2*n)+ep*a,np.eye(2*n)+ep*b
        orient = np.kron(orientation,np.eye(n))
        rho = embed(ah,theta*orient@u@orient.conj().T/(2*n),r,n)
        sigma = embed(bh,theta*orient@ss@orient.conj().T/(2*n),r,n)
        ke = [np.pad(np.eye(r),((0,1),(0,n)))]
        for i in range(n):
            k = np.zeros((r+1,r+n)); k[r,r+i]=1
            ke.append(k)
        kraus = [np.kron(np.eye(2),k) for k in ke]
        close(sum(k.conj().T@k for k in kraus),np.eye(2*(r+n)),"physical CPTP")
        channel = lambda a: sum(k@a@k.conj().T for k in kraus)
        rt,st = channel(rho),channel(sigma)
        close(ptr(rho,r+n),p,"actual P"); close(ptr(sigma,r+n),q,"actual Q")
        close(ptr(rt,r+1),p,"output P"); close(ptr(st,r+1),q,"output Q")
        sy,syt = eigfun(sigma,np.sqrt),eigfun(st,np.sqrt)
        y,yt = sy@np.kron(l,np.eye(r+n))@sy,syt@np.kron(l,np.eye(r+1))@syt
        close(np.trace(y),1,"full input return mass"); close(np.trace(yt),1,"full output return mass")
        e,et = tn(rho-y),tn(rt-yt)
        gap,gapt = rel(rho,sigma)-rel(p,q),rel(rt,st)-rel(p,q)
        debit,loss = gap-gapt,e-et
        close(debit,theta*rel(u/(2*n),ss/(2*n)),"actual entropy debit")
        require(gapt>0 and gap>0,"actual positive gaps")
        tailroot = eigfun(ss,np.sqrt)
        h = u-tailroot@np.kron(np.diag(lv),np.eye(n))@tailroot
        zh = tailroot[:n,n:]
        close(np.trace(h[:n,:n]),al*n-g*hs2(zh),"signed minus trace")
        close(np.trace(h[n:,n:]),-be*n+g*hs2(zh),"signed plus trace")
        close(loss,theta*(tn(h)/(2*n)-g/2),"head/tail residual difference")
        yh = eigfun(bh,np.sqrt)@np.kron(l,np.eye(r))@eigfun(bh,np.sqrt)
        close(et,tn(ah-yh)+theta*g/2,"actual head contribution")
        close(np.trace(y)-np.trace(yh),theta*np.trace(l)/2,"return tail mass distinct from source")
        drift = tn(channel(y)-yt)
        if kind == "tracial":
            require(0<loss<=theta*(44/61)*ep*ep+1e-12,"quadratic tracial loss")
            require(6*debit-(e+et)*loss>=(7/61)*theta*ep*ep-1e-12,"tracial gain")
            close(channel(y),yt,"tracial benchmark transport")
            inv = eigfun(st,lambda w:1/np.sqrt(w))
            def decoder(v):
                supported = inv@v@inv
                proj = eigfun(st,lambda w:np.ones_like(w))
                return sy@sum(k.conj().T@supported@k for k in kraus)@sy + np.trace((np.eye(len(st))-proj)@v)*sigma
            close(decoder(yt),y,"reference reverse returns")
            close(tn(rho-decoder(rt)),theta*ep,"linear tracial source error")
        else:
            k = 2+2*max(al,be)
            cc = g-2*k*ep-(abs(al-be)+g*ep)**2/g
            require(min(al,be)>k*ep and cc>4*(1+ep)/3,"coherent actual likelihood criterion")
            require(max(loss,0)<=2*(1+ep)*debit/cc+2e-12,"coherent loss/debit")
            require(6*debit-(e+et)*loss >= (6-8*(1+ep)/cc)*debit-2e-12,"coherent surplus")
            hs = hs2(a-b)
            require(theta*ep*ep*hs/(4*n*(1+ep))-2e-12<=debit<=theta*ep*ep*hs/(4*n*(1-ep))+2e-12,
                    "two-sided entropy Hessian")
            if kind == "coherent" and style == "plain":
                require(np.linalg.norm(a@b-b@a)>1 and drift>1e-7,"noncommuting perturbations and benchmark drift")
            if kind == "equal":
                require(abs(debit)<2e-12 and loss<=2e-12,"zero-debit endpoint")
        rows.append(dict(kind=kind,head=style,r=r,n=n,alpha=float(al),beta=float(be),
                         noncommuting_PQ=bool(np.linalg.norm(p@q-q@p)>1e-9),
                         loss=loss,debit=debit,output_gap=gapt,benchmark_drift=drift,
                         debit_exactly_zero=(kind == "equal"),
                         surplus_gain=et*et-e*e+6*debit,input_score=e*e/gap,output_score=et*et/gapt))
    return dict(status="passed",configurations=len(rows),fixtures=rows,
                qualification="Floating-point corroboration, not directed intervals or an all-size proof; no expander gap certified. At A=B the exact debit is zero; its raw floating result records roundoff.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository",type=Path,default=Path("/Users/macstudio/omega/trureturing-source-theories"))
    parser.add_argument("--inputs-root",type=Path,default=ROOT.parent)
    parser.add_argument("--math-only",action="store_true",help="portable algebra and matrix checks without the Theory checkout or original input directories")
    args = parser.parse_args()
    source = ({"status":"not-run", "reason":"--math-only requested"} if args.math_only
              else source_checks(args.repository,args.inputs_root))
    algebra = exact_algebra()
    physical = physical_replays()
    print(json.dumps(dict(status="passed",source=source,exact_algebra=algebra,physical_replays=physical,
                         replay_script=identity(Path(__file__).read_bytes()),
                         versions=dict(numpy=np.__version__,sympy=s.__version__),
                         writes_by_script=0,native_capacity_command_run=False,
                         note="Pinned capacity predicate checked on exact in-memory append; no Git object/index mutation"),indent=2))


if __name__ == "__main__":
    main()
