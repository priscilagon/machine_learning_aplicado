import glob, nbformat
for f in sorted(glob.glob("**/*.ipynb", recursive=True)):
    nbformat.validate(nbformat.read(f, as_version=4))
    print("ok", f)
