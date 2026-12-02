# The plays file of a Train batch, kept past its artifact

`46674645824/` holds round 1's Train batch's `plays.json.gz` (the `families` artifact, kept by GitHub only one day for a
batch that is not a trial), split in parts under 100 MB: `cat plays.json.gz.* > plays.json.gz`, checked against
`sha256`. Read by the "Export match reports" workflow when the artifact is gone. Nothing here is a play changed: the
file is the artifact's, byte for byte (downloaded 2026-12-01 after the batch finished; unzipped 1,287,478,872 bytes,
the size the export of 2026-12-02 15:33 UTC read from the artifact itself).
