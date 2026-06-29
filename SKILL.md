---
name: "large-editor"
description: "Handles large-scale code deletion operations. Invoke when Trae's edit tool fails to process large line counts (typically >100 lines)."
---

# Large Editor

This skill provides robust large-scale code deletion capabilities when the built-in Edit tool encounters limitations with massive line deletions.

## Purpose

The standard Edit tool in Trae may fail or become unreliable when attempting to delete very large blocks of code (typically over 100 lines). This skill implements a more reliable approach for such scenarios.

## When to Use

- **Automatic Invocation**: When edit operations fail due to line count limitations
- **Manual Invocation**: User explicitly requests large-scale deletion
- **Threshold**: Typically for deletions exceeding 100 lines

## Features

1. **Unlimited Line Deletion**: No maximum line count restriction
2. **Encoding Support**: Properly handles various file encodings (UTF-8, GBK, etc.)
3. **Safe Operations**: Implements validation and error handling
4. **Step-by-Step Processing**: Reduces risk through incremental operations

## Usage

### Basic Deletion
Delete a range of lines from a file:
```
Delete lines 50-500 from file.ext
```

### Pattern-Based Deletion
Delete code blocks matching specific patterns:
```
Delete all console.log statements between lines 100-1000
```

### Context-Aware Deletion
Delete entire functions or classes:
```
Delete the entire processData function (lines 200-800)
```

## Script Usage

This skill includes a Python script for reliable large-scale deletions:

### Prerequisites
```bash
# Install dependencies
pip install chardet
```

### Script Location
`scripts/large_delete.py` - Main deletion script
`scripts/requirements.txt` - Python dependencies

### When to Use the Script
- File size > 10MB
- Line count > 10,000
- Edit tool fails repeatedly
- Complex pattern matching needed

### Script Commands

**Basic Line Deletion:**
```bash
python .trae/skills/large-editor/scripts/large_delete.py <file> --lines <start> <end>
```

**Pattern Deletion:**
```bash
python .trae/skills/large-editor/scripts/large_delete.py <file> --pattern "<regex>"
```

**With Range:**
```bash
python .trae/skills/large-editor/scripts/large_delete.py <file> --pattern "<regex>" --start 100 --end 1000
```

**Rollback:**
```bash
python .trae/skills/large-editor/scripts/large_delete.py <file> --rollback <backup_file>
```

## Implementation Strategy

### Strategy 1: Python Script (Recommended for large files)
1. **Check prerequisites** - Ensure Python and chardet are available
2. **Call the script** with appropriate parameters
3. **Monitor output** for success/failure messages
4. **Verify results** by reading the modified file

### Strategy 2: Trae Native Tools (For moderate sizes)
1. **Read the file** with proper encoding detection
2. **Split into segments** if extremely large (>10,000 lines)
3. **Process deletion** using reliable file operations
4. **Validate result** before confirming success
5. **Provide rollback information** if needed

## Safety Measures

- Always creates a backup before deletion
- Validates file integrity after operation
- Provides clear feedback on operation status
- Handles encoding issues gracefully

## Error Handling

- File not found: Clear error message
- Encoding issues: Automatic detection and conversion
- Permission errors: User notification
- Partial failures: Rollback capability

## Best Practices

1. **Specify exact line numbers** when possible
2. **Provide context** for complex deletions
3. **Verify deletion range** before execution
4. **Use preview mode** for critical operations

## Integration with Trae

This skill seamlessly integrates with Trae's workflow:
- Automatically invoked when Edit tool limitations are detected
- Can be manually called for specific large-scale operations
- Maintains compatibility with Trae's permission and safety systems

## Examples

### Example 1: Simple Line Range Deletion
```
User: Delete lines 150-600 from src/components/LargeComponent.tsx
Action: Read file → Split if needed → Delete range → Validate → Confirm
```

### Example 2: Function Removal
```
User: Remove the entire legacyHandler function (approximately 800 lines)
Action: Locate function boundaries → Confirm range → Delete → Validate
```

### Example 3: Bulk Pattern Deletion
```
User: Delete all debug comments in the file (scattered across 2000 lines)
Action: Read file → Identify patterns → Delete in chunks → Validate
```

## Limitations

- Currently supports deletion operations only
- Requires clear line number specification
- Not optimized for real-time collaborative editing scenarios