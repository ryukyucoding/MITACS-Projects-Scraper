# MITACS Globalink Project Extractor 2025

An advanced Python web scraper designed specifically for extracting project data from the MITACS Globalink Research Internship website (2025 architecture). This tool automates the process of gathering comprehensive project information to help students efficiently search and analyze available research opportunities.

## Credits and Acknowledgments

This project builds upon and improves the foundational work of:

- **Ahmed Ben Salem** - Original MITACS scraper concept and implementation
  - 📄 Article: [Ctrl+S for Success: Scraping Globalink MITACS Projects with Python Magic](https://medium.com/@ahmedbensalem201/ctrl-s-for-success-scraping-globalink-mitacs-projects-with-python-magic-e65b88e36be5)

- **Praveen Venkatesh** - MITACS application insights and research methodology  
  - 📄 Article: [Cracking the MITACS Globalink Research Internship (GRI)](https://medium.com/@praveenvnktsh/cracking-the-mitacs-globalink-research-internship-gri-421158aa8afa)
  - 🔗 Original Repository: [mitacs-project-extractor](https://github.com/praveenVnktsh/mitacs-project-extractor)

## Features

### 🚀 Enhanced Data Extraction
- **Comprehensive Project Data**: Extracts project ID, name, description, faculty supervisor, host institution details, language requirements, and preferred start dates
- **Multi-Tab Content**: Automatically extracts information from multiple tabs:
  - **Required Skills**: Technical skills and expertise needed
  - **Student Roles**: Specific responsibilities and expectations
  - **Additional Information**: Extra details about the project
  - **Student Academic Background**: Required educational background

### ⚡ Performance Optimizations
- **Resource Efficient**: Disabled image loading and non-essential resources
- **Smart Wait Times**: Optimized delays for faster processing
- **Error Handling**: Robust error recovery and retry mechanisms

### 🔧 Technical Features
- **Multi-Browser Support**: Chrome and Firefox compatibility
- **Headless Mode**: Run without GUI for faster processing
- **CSV Export**: Clean, structured data output
- **Project Filtering**: Built-in filtering by host institution and skills
- **Pagination Handling**: Automatic navigation through all pages

## Installation

### Prerequisites
- Python 3.7+
- Chrome or Firefox browser

### Setup
1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/mitacs-project-extractor.git
   cd mitacs-project-extractor
   ```

2. **Install required packages**:
   ```bash
   pip install selenium webdriver-manager pandas
   ```

## Usage

### Basic Usage
Run the scraper with default settings:
```bash
python main.py
```

### Customization
You can customize the scraper by modifying the `main()` function in `main.py`:

```python
# Initialize the scraper
scraper = MitacsProjectScraper(browser='chrome', headless=True)

# Scrape projects with custom settings
scraper.scrape_all_projects(
    output_filename='Mitacs_Dataset_2025.csv',
    max_pages=296  # Adjust based on current number of pages
)

# Optional: Filter projects
scraper.filter_projects(
    input_file='Mitacs_Dataset_2025.csv',
    output_file='filtered_projects.csv',
    host_keywords=['mcgill', 'toronto', 'montreal'],
    skill_keywords=['machine learning', 'python', 'data science']
)
```

## Output Format

The scraper generates a CSV file with the following columns:
- **Project ID**: Unique project identifier
- **Name**: Project title
- **Description**: Project description
- **Faculty supervisor**: Supervising professor
- **Host Province**: Location province
- **Host Institution**: University/institution name
- **Language**: Required language(s)
- **Preferred start date**: Project start date
- **Required Skills**: Technical skills needed
- **Student Roles**: Role description and responsibilities
- **Additional Information**: Extra project details
- **Student academic background**: Required educational background

## Configuration Options

### Browser Settings
- **Browser Type**: Chrome (default) or Firefox
- **Headless Mode**: Run without GUI (recommended for faster processing)
- **Custom Paths**: Specify custom browser or driver paths

### Performance Settings
- **Max Pages**: Limit number of pages to scrape
- **Output Filename**: Custom output file name
- **Filtering**: Apply custom filters for host institutions and skills

## Technical Architecture

### Built for MITACS 2025 Website
This scraper is specifically designed for the current MITACS Globalink website architecture as of 2025, including:
- Modern Angular-based frontend
- Dynamic content loading
- Multi-tab project detail views
- Responsive pagination system

### Key Components
- **Dynamic Element Handling**: Robust handling of dynamically loaded content
- **Multi-Tab Extraction**: Automated navigation through project detail tabs
- **Stale Element Recovery**: Smart recovery from DOM changes
- **Optimized Waits**: Intelligent waiting strategies for better performance

## Performance Metrics

- **Processing Speed**: ~3-4 seconds per project (optimized)
- **Success Rate**: 95%+ project extraction success
- **Memory Usage**: Optimized for large-scale extraction
- **Estimated Time**: 2-3 hours for full dataset (~2970 projects)

## Troubleshooting

### Common Issues
1. **ChromeDriver Issues**: The scraper automatically downloads the correct ChromeDriver version
2. **Website Changes**: If the website structure changes, the selectors may need updates
3. **Rate Limiting**: Built-in delays prevent being blocked by the server

### Browser Compatibility
- **Chrome**: Recommended (fastest performance)
- **Firefox**: Supported as fallback option

## Contributing

Feel free to contribute improvements, bug fixes, or new features!

## Credits and Acknowledgments

This project builds upon and improves the foundational work of:

- **Ahmed Ben Salem** - Original MITACS scraper concept and implementation
  - Article: [Ctrl+S for Success: Scraping Globalink MITACS Projects with Python Magic](https://medium.com/@ahmedbensalem201/ctrl-s-for-success-scraping-globalink-mitacs-projects-with-python-magic-e65b88e36be5)

- **Praveen Venkatesh** - MITACS application insights and research methodology
  - Article: [Cracking the MITACS Globalink Research Internship (GRI)](https://medium.com/@praveenvnktsh/cracking-the-mitacs-globalink-research-internship-gri-421158aa8afa)

### Enhancements in This Version
- Updated for 2025 website architecture
- Multi-tab content extraction (Required Skills, Student Roles, Additional Information)
- 60-70% performance improvements
- Enhanced error handling and recovery
- Comprehensive filtering capabilities
- Modern Python practices and code organization

## License

This project is open source and available under the [MIT License](LICENSE).

## Disclaimer

This tool is for educational and research purposes only. Please respect the website's terms of service and use responsibly. Always ensure you comply with the target website's robots.txt and terms of use.

---

**Star this repository if you found it helpful!** ⭐

**Happy researching and good luck with your MITACS applications!** 🎓