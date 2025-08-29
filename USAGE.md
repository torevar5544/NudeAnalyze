# Usage Guide

## Getting Started

1. **Launch the application:**
   ```bash
   python main.py
   ```

2. **Select a directory to scan:**
   - Click "Select Directory" in the left panel
   - Choose the folder containing files from your smartphone
   - The scan button will become enabled

3. **Configure threat keywords (optional):**
   - Click "Manage Keywords" to customize threat detection
   - Add or remove keywords based on your requirements
   - Keywords are case-insensitive and match partial words

4. **Start scanning:**
   - Click "Start Scan" to begin analysis
   - Monitor progress in the progress bar
   - The scan can be stopped at any time

## Understanding Results

### File Categories

Files are automatically organized into:
- **Images**: Photos, screenshots, graphics
- **Videos**: Video files and recordings
- **Documents**: PDFs, Word docs, text files
- **Audio**: Music and audio recordings
- **Executables**: Programs and scripts
- **Archives**: ZIP, RAR, and compressed files
- **Suspicious**: Files with potentially harmful extensions
- **Unknown**: Unrecognized file types

### Threat Detection

The application uses three AI-powered detection methods:

#### 1. Object Detection (YOLO)
- Detects physical objects in images
- Identifies weapons, drugs, and other harmful items
- Provides confidence scores and threat levels
- **Threat Levels:**
  - Level 3 (High): Weapons, guns, knives
  - Level 2 (Medium): Syringes, suspicious objects
  - Level 1 (Low): Context-dependent items

#### 2. NSFW Content Detection
- Identifies inappropriate or adult content
- Uses specialized AI models for accuracy
- Flags content above configurable thresholds
- **Confidence Levels:**
  - 90%+: High confidence detection
  - 75-89%: Medium confidence
  - 60-74%: Low confidence (configurable threshold)

#### 3. Text Analysis (OCR + NLP)
- Extracts text from images using OCR
- Analyzes text for threat keywords
- Provides context around detected keywords
- Uses natural language processing for enhanced analysis

## Managing Threat Keywords

### Default Keywords
The application comes with a comprehensive list of threat keywords including:
- Violence-related terms
- Weapon references
- Drug-related terms
- Self-harm indicators

### Customizing Keywords
1. Click "Manage Keywords" in the main window
2. **Add single keywords:** Type in the input field and click "Add"
3. **Add multiple keywords:** Use the text area for bulk additions
4. **Remove keywords:** Select from the list and click "Remove Selected"
5. **Search keywords:** Use the search box to filter the list
6. **Reset to defaults:** Click "Reset to Defaults" to restore original list

### Keyword Matching
- Keywords are matched case-insensitively
- Partial word matching is supported
- Context is provided for each match
- NLP analysis enhances detection accuracy

## Viewing Reports

### Summary Tab
- High-level overview of scan results
- Total files and threats detected
- Quick status indicators

### Threats Detected Tab
- Detailed list of all detected threats
- Organized by detection method
- Click items for additional details

### File Categories Tab
- Complete breakdown of file organization
- File counts and sizes by category
- Sample file listings

## Exporting Reports

### Text Reports
- Human-readable format
- Complete scan details
- Easy to share and archive

### PDF Reports
- Professional formatting
- Executive summary
- Detailed findings tables
- Suitable for official documentation

### Report Contents
Both formats include:
- Executive summary with key findings
- Detailed threat analysis
- File categorization results
- Error logs (if any)
- Timestamps and metadata

## Best Practices

### Before Scanning
1. **Organize source files:** Group files logically before scanning
2. **Check disk space:** Ensure adequate space for reports and temp files
3. **Close other applications:** Free up system resources for better performance
4. **Review keywords:** Customize threat keywords for your specific needs

### During Scanning
1. **Monitor progress:** Watch the progress bar and status messages
2. **Don't interrupt:** Let scans complete for accurate results
3. **Check system resources:** Monitor CPU and memory usage
4. **Be patient:** Large directories may take significant time

### After Scanning
1. **Review all threats:** Manually verify AI detections
2. **Export reports:** Save results for documentation
3. **Take action:** Address any legitimate threats found
4. **Archive results:** Keep reports for future reference

## Performance Tips

### Optimizing Scan Speed
- **Use SSD storage** for faster file access
- **Close unnecessary applications** to free up RAM
- **Scan smaller directories** in batches if needed
- **Enable GPU acceleration** if available

### Managing Memory Usage
- Monitor system memory during large scans
- Consider scanning subdirectories separately for very large datasets
- Close the application between scans to free memory

### Improving Accuracy
- **Keep AI models updated** by reinstalling packages periodically
- **Customize keywords** based on your specific use case
- **Review false positives** and adjust thresholds accordingly
- **Combine multiple detection methods** for comprehensive analysis

## Troubleshooting

### Common Issues

**Scan fails to start:**
- Verify directory exists and is accessible
- Check file permissions
- Ensure no files are locked by other applications

**Low detection accuracy:**
- Update AI models to latest versions
- Adjust confidence thresholds in config
- Add more specific threat keywords

**Application crashes:**
- Check system resources (RAM, disk space)
- Verify all dependencies are installed
- Review error logs in the logs directory

**Slow performance:**
- Reduce concurrent processing threads
- Scan smaller directories
- Use GPU acceleration if available

### Getting Help

1. Check the installation guide for dependency issues
2. Review error messages in the application
3. Check the logs directory for detailed error information
4. Ensure your system meets minimum requirements

## Security Notes

- **Review results manually:** AI detection is not 100% accurate
- **Protect sensitive data:** Be careful with report contents
- **Use appropriate permissions:** Run with minimal required privileges
- **Keep software updated:** Regularly update dependencies for security patches
- **Validate sources:** Only scan files from trusted sources when possible

## Advanced Configuration

### Custom Models
- Replace YOLO models in the detection module
- Adjust confidence thresholds in config.json
- Add custom object classes for detection

### Integration
- The modular design allows easy integration with other systems
- API endpoints can be added for remote scanning
- Database integration for result storage

### Automation
- Command-line interface can be added for batch processing
- Scheduled scanning with cron jobs or task scheduler
- Integration with file monitoring systems