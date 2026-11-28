# Write Policy

Run the controlled write pipeline:

```text
NEW INFORMATION
-> IDENTIFY
-> ASSESS VALUE
-> SEARCH EXISTING MEMORY
-> VALIDATE SOURCE
-> CLASSIFY
-> WRITE
-> VERIFY PERSISTENCE
-> UPDATE INDEX
```

Use atomic replacement or transaction mechanisms when available. Verify every
important write and preserve a recoverable previous version.
