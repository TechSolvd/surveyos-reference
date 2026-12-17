"""Sign an independent publication history and optionally publish to the private target.

Run from the repository root with the complete reviewed change staged.
Local archive refs and working files are never rewritten.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from github import repo, setup, api, gh

BASE = 'adaecdbee7f1cc814eff3110415381380fd65efd'
INITIAL = '35a67b14c4fa775e36922362e0049894eed59aff'
TARGET = 'https://github.com/' + repo + '.git'
BRANCH = 'research/federal-south-carolina'


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def sign(tree, title, parent=None):
    args = ['commit-tree', '-S', tree, '-m', title]
    if parent:
        args += ['-p', parent]
    return git(*args)


def prepare():
    if git('rev-parse','HEAD') != INITIAL:
        raise RuntimeError('Expected the preserved initial branch with staged follow-up')
    if git('diff','--name-only') or git('ls-files','--others','--exclude-standard'):
        raise RuntimeError('Review unstaged or untracked files before signing')
    tree = git('write-tree')
    if tree == git('rev-parse',INITIAL+'^{tree}'):
        raise RuntimeError('No follow-up staged')
    public = git('config','--get','user.signingkey')
    if not public.startswith(('ssh-ed25519 ', 'ssh-rsa ', 'ecdsa-')):
        raise RuntimeError('Expected the maintainer public SSH signing key in Git configuration')
    if public.split()[1] in Path('.github/research-signers').read_text():
        raise RuntimeError('Research key cannot sign the publication')
    subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-v'],check=True)
    with tempfile.TemporaryDirectory() as folder:
        allowed = Path(folder)/'allowed_signers'
        allowed.write_text('maintainer '+public+'\n')
        main = sign(git('rev-parse',BASE+'^{tree}'),'chore: initialize reference research repository')
        initial = sign(git('rev-parse',INITIAL+'^{tree}'),'feat: catalog federal and South Carolina reference data',main)
        final = sign(tree,'feat: verify reference access, commercial permissions and coverage',initial)
        for commit in (main,initial,final):
            git('-c','gpg.ssh.program=ssh-keygen','-c','gpg.ssh.allowedSignersFile='+str(allowed),
                'verify-commit',commit)
    for name,commit in [('main',main),('research',final)]:
        git('update-ref','refs/surveyos-publication/'+name,commit)
        print(name,commit)
    return main,final


def publish(main,final,create):
    numbers = setup(create)
    if git('ls-remote','--heads',TARGET):
        raise RuntimeError('Expected an empty private repository. Never force-push existing work.')
    git('push','--atomic',TARGET,main+':refs/heads/main',final+':refs/heads/'+BRANCH)
    if json.loads(api(''))['default_branch'] != 'main':
        api('','-X','PATCH','-f','default_branch=main')
    body = ('Federal and South Carolina evidence review with offline validation. '
            'See reports/verification.md for open questions and exclusions.\n\n'
            + '\n'.join('Closes #'+str(n) for n in numbers[:5]))
    print(gh('pr','create','--repo',repo,'--base','main','--head',BRANCH,
             '--title','feat: catalog and verify federal and South Carolina references','--body',body))


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--publish',action='store_true')
    parser.add_argument('--create',action='store_true')
    args=parser.parse_args()
    if args.create and not args.publish:
        parser.error('--create requires --publish')
    main,final=prepare()
    if args.publish:
        publish(main,final,args.create)
