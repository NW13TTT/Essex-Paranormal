"""Reassemble the retained original and streaming copy before Wrangler builds."""
import hashlib
from pathlib import Path
from tempfile import NamedTemporaryFile

root = Path(__file__).resolve().parents[1]
media = root / 'media' / 'terrified-investigator'

for directory, output, checksum in (
    ('original', media / 'trailer-original.mp4',
     '889c31cdf73f1f588b5450f8cd9e26fc2b3e2179b10523fdef60ab5b4d11fdd3'),
    ('playback', root / 'public/books/darkness-trailer.mp4',
     'b99aeb954112dc00480076a7496677fd3d5dc8aa300f6d3f786803425b936f52'),
):
    digest = hashlib.sha256()
    with NamedTemporaryFile(dir=output.parent, delete=False) as temporary:
        staged = Path(temporary.name)
        try:
            for part in sorted((media / directory).glob('*.part')):
                chunk = part.read_bytes()
                digest.update(chunk)
                temporary.write(chunk)
            if digest.hexdigest() != checksum:
                raise ValueError(f'{directory} trailer fragments failed checksum verification')
            temporary.close()
            staged.chmod(0o644)
            staged.replace(output)
        finally:
            staged.unlink(missing_ok=True)
