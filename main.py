from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import StaleElementReferenceException
import os
import sys

class MitacsProjectScraper:
    def __init__(self, browser='chrome', headless=True, browser_path=None, driver_path=None):
        """
        Initialize the MITACS project scraper
        
        Args:
            browser (str): Browser to use ('chrome' or 'firefox', default: 'chrome')
            headless (bool): Run browser in headless mode (default: True)
            browser_path (str): Path to browser executable (optional)
            driver_path (str): Path to driver executable (optional)
        """
        self.driver = None
        self.writeFile = None
        self.browser = browser.lower()
        
        if self.browser == 'chrome':
            self._setup_chrome(headless, browser_path, driver_path)
        elif self.browser == 'firefox':
            self._setup_firefox(headless, browser_path, driver_path)
        else:
            raise ValueError("Browser must be either 'chrome' or 'firefox'")
    
    def _setup_chrome(self, headless, chrome_path, chromedriver_path):
        """Setup Chrome WebDriver"""
        # Setup Chrome options
        chrome_options = ChromeOptions()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        # Speed optimizations (keep JavaScript enabled for dynamic site)
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-images")
        chrome_options.add_argument("--disable-background-timer-throttling")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        chrome_options.add_argument("--disable-backgrounding-occluded-windows")
        
        # Disable loading of images and other non-essential resources
        prefs = {
            "profile.managed_default_content_settings.images": 2,
            "profile.default_content_setting_values.notifications": 2,
            "profile.managed_default_content_settings.plugins": 2,
            "profile.managed_default_content_settings.popups": 2,
            "profile.managed_default_content_settings.geolocation": 2,
            "profile.managed_default_content_settings.media_stream": 2,
        }
        chrome_options.add_experimental_option("prefs", prefs)
        
        # Set Chrome binary location if provided
        if chrome_path:
            chrome_options.binary_location = chrome_path
        
        # Setup chromedriver service
        if chromedriver_path and os.path.exists(chromedriver_path):
            service = Service(executable_path=chromedriver_path)
        else:
            # Use webdriver_manager to automatically download chromedriver
            service = Service(ChromeDriverManager().install())
        
        # Initialize the driver
        try:
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            print("Chrome driver initialized successfully")
        except Exception as e:
            print(f"Error initializing Chrome driver: {e}")
            sys.exit(1)
    
    def _setup_firefox(self, headless, firefox_path, geckodriver_path):
        """Setup Firefox WebDriver"""
        # Setup Firefox options
        firefox_options = FirefoxOptions()
        if headless:
            firefox_options.add_argument("--headless")
        
        # Set Firefox binary location if provided
        if firefox_path:
            firefox_options.binary_location = firefox_path
        
        # Setup geckodriver service
        if geckodriver_path and os.path.exists(geckodriver_path):
            service = Service(executable_path=geckodriver_path)
        else:
            # Use webdriver_manager to automatically download geckodriver
            service = Service(GeckoDriverManager().install())
        
        # Initialize the driver
        try:
            self.driver = webdriver.Firefox(service=service, options=firefox_options)
            print("Firefox driver initialized successfully")
        except Exception as e:
            print(f"Error initializing Firefox driver: {e}")
            sys.exit(1)
    
    def navigate_to_projects_page(self):
        """Navigate to the MITACS projects page"""
        try:
            self.driver.get("https://globalink.mitacs.ca/#/student/application/projects")
            print("Navigated to MITACS projects page")
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.CLASS_NAME, "col-12"))
            )
        except Exception as e:
            print(f"Error navigating to projects page: {e}")
            raise
    
    def next_page(self):
        """Navigate to the next page of projects"""
        try:
            elements = self.driver.find_elements(By.XPATH, 
                '//button[@class="p-ripple p-element p-paginator-next p-paginator-element p-link"]')[0]
            print(f"Next page button found: {elements}")
            self.driver.execute_script("arguments[0].click();", elements)
        except Exception as e:
            print(f"Error clicking next page: {e}")
    
    def popup(self, element, i):
        """Click on 'View Detail' button for a specific project"""
        try:
            # Find all View Detail buttons
            view_detail_buttons = self.driver.find_elements(By.XPATH, 
                "//span[@class='p-button-label' and text()='View Detail']")
            
            if i < len(view_detail_buttons):
                button = view_detail_buttons[i]
                # Scroll to the button to ensure it's visible
                self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
                time.sleep(0.1)
                
                # Click the button
                self.driver.execute_script("arguments[0].click();", button)
                
                # Wait for popup to appear
                WebDriverWait(self.driver, 3).until(
                    EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'p-dialog') or contains(@class, 'modal')]"))
                )
                time.sleep(0.3)  # Reduced wait for content to load
                
        except Exception as e:
            print(f"Error opening popup for project {i}: {e}")
    
    def click_tab(self, tab_name):
        """Click on a specific tab by name"""
        try:
            # Reduced wait time
            time.sleep(0.3)
            
            # First, wait for any tab to be present to ensure popup is loaded
            try:
                WebDriverWait(self.driver, 3).until(
                    EC.presence_of_element_located((By.XPATH, "//*[contains(@class, 'p-tabview') or contains(@role, 'tab')]"))
                )
            except:
                print(f"No tab container found in popup for {tab_name}")
                return False
            
            # Try multiple selectors for the tab button
            selectors = [
                f"//button[contains(text(), '{tab_name}')]",
                f"//a[contains(text(), '{tab_name}')]", 
                f"//li[@role='tab'][contains(., '{tab_name}')]",
                f"//div[@role='tab'][contains(text(), '{tab_name}')]",
                f"//*[contains(@class, 'p-tabview-nav-link') and contains(text(), '{tab_name}')]",
                f"//*[text()='{tab_name}']",
                f"//*[contains(@class, 'p-element') and contains(text(), '{tab_name}')]"
            ]
            
            element_found = False
            for i, selector in enumerate(selectors):
                try:
                    # Re-find element each time to avoid stale element references
                    elements = self.driver.find_elements(By.XPATH, selector)
                    if elements:
                        element = elements[0]
                        # Check if element is displayed and enabled
                        if element.is_displayed() and element.is_enabled():
                            # Try both click methods
                            try:
                                element.click()
                            except:
                                self.driver.execute_script("arguments[0].click();", element)
                            element_found = True
                            print(f"Successfully clicked {tab_name} tab")
                            break
                except Exception as e:
                    continue
            
            if not element_found:
                print(f"No '{tab_name}' tab found, skipping action")
                
            return element_found
                
        except Exception as e:
            print(f"Error clicking '{tab_name}' tab: {e}")
            return False

    def more(self):
        """Click on the 'Required Skills' tab"""
        return self.click_tab('Required Skills')
    
    def student_roles(self):
        """Click on the 'Student Roles' tab"""
        return self.click_tab('Student Roles')
    
    def additional_info(self):
        """Click on the 'Additional Information' tab"""
        return self.click_tab('Additional Information')
    
    def extract_tab_content(self, tab_name):
        """Extract content from a specific tab"""
        try:
            # Reduced wait time
            time.sleep(0.2)
            
            # Try multiple selectors to find tab content
            content = f"No {tab_name} available"
            
            # Look for the content in the active tab panel
            content_selectors = [
                "//div[@role='tabpanel' and @aria-hidden='false']//p",
                "//div[contains(@class, 'p-tabview-panel') and not(contains(@style, 'display: none'))]//p",
                "//p-tabpanel[not(@hidden)]//p",
                "//div[@role='tabpanel'][not(@hidden)]//p",
                "//div[@role='tabpanel' and @aria-hidden='false']//div",
                "//div[@role='tabpanel' and @aria-hidden='false']//*[text()]"
            ]
            
            for selector in content_selectors:
                content_elements = self.driver.find_elements(By.XPATH, selector)
                for element in content_elements:
                    try:
                        text = element.text.strip()
                        if text and len(text) > 10:  # Must be substantial text
                            content = text
                            print(f"Found {tab_name} content: {text[:50]}...")
                            return content
                    except:
                        continue
                        
            return content
                    
        except Exception as e:
            print(f"Error extracting {tab_name} content: {e}")
            return f"No {tab_name} available"
    
    def close(self):
        """Close popup by pressing ESC key"""
        try:
            # Try multiple methods to close the popup
            close_methods = [
                # Method 1: ESC key
                lambda: self.driver.find_element(By.XPATH, "//body").send_keys(Keys.ESCAPE),
                # Method 2: Click close button
                lambda: self.driver.find_element(By.XPATH, "//button[contains(@class, 'p-dialog-header-close')]").click(),
                # Method 3: Click X button
                lambda: self.driver.find_element(By.XPATH, "//span[contains(@class, 'p-dialog-header-close-icon')]").click(),
            ]
            
            for method in close_methods:
                try:
                    method()
                    # Wait for popup to close
                    WebDriverWait(self.driver, 3).until(
                        EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'p-dialog-mask')]"))
                    )
                    break
                except:
                    continue
                    
            time.sleep(0.1)  # Reduced wait after closing
            
        except Exception as e:
            print(f"Error closing popup: {e}")
    
    def wait_for_loading(self):
        """Wait for any loading animations to complete"""
        a = 1
        while a > 0:
            a = len(self.driver.find_elements(By.ID, 'waitBox'))
            time.sleep(0.1)
            print('.', end='')
        print()
    
    def extract_project_details(self):
        """Extract details from all projects on the current page"""
        try:
            elements = self.driver.find_elements(By.XPATH, 
                "//div[contains(@class, 'col-12') and contains(@class, 'col-md-12') and contains(@class, 'ng-star-inserted')]")
            curPID = 0
            
            for i, element in enumerate(elements, start=0):
                try:
                    # Extract basic project information
                    idName = element.find_elements(By.CLASS_NAME, 'row')
                    header = idName[0].text.split('\n')
                    pid = header[0].split()[-1]
                    curPID = pid
                    
                    # Extract description and project name
                    description_element = idName[1].find_elements(By.CLASS_NAME, 'col-9')[0].text
                    name = description_element.split('\n')[0]
                    name = name.replace(',', ';')
                    description = description_element.split('\n')[1].replace(',', ';')
                    
                    # Extract host details
                    hostDetails = element.find_element(By.CLASS_NAME, 'col-3').text.split('\n')
                    prof = hostDetails[0].split(':')[-1].strip().replace(',', ';')
                    hostProvince = hostDetails[1].split(':')[-1].strip().replace(',', ';')
                    hostUniv = hostDetails[2].split(':')[-1].strip().replace(',', ';')
                    language = hostDetails[5].split(':')[-1].strip().replace(',', ';')
                    startDate = hostDetails[6].split(':')[-1].strip().split('(')[0].strip().replace(',', ';')
                    
                    # Open project details popup
                    self.popup(element, i)
                    
                    # Extract student academic background
                    hehe = self.driver.find_elements(By.CLASS_NAME, 'detailRow')
                    if len(hehe) >= 7:
                        try:
                            hehehe = hehe[6].find_elements(By.TAG_NAME, 'td')[-1].text
                        except StaleElementReferenceException:
                            hehehe = 'None'
                    else:
                        hehehe = 'None'
                    hehehe = hehehe.replace(',', ';')
                    
                    # Extract information from all tabs
                    
                    # Extract Required Skills
                    if self.more():
                        skill = self.extract_tab_content("Required Skills")
                    else:
                        skill = "No Required Skills available"
                    
                    # Extract Student Roles
                    if self.student_roles():
                        student_roles = self.extract_tab_content("Student Roles")
                    else:
                        student_roles = "No Student Roles available"
                    
                    # Extract Additional Information
                    if self.additional_info():
                        additional_info = self.extract_tab_content("Additional Information")
                    else:
                        additional_info = "No Additional Information available"
                    
                    # Close popup
                    self.close()
                    
                    # Clean up data by replacing commas with semicolons
                    skill = skill.replace(',', ';')
                    student_roles = student_roles.replace(',', ';')
                    additional_info = additional_info.replace(',', ';')
                    
                    print(f"Extracted project {pid}: {name[:50]}...")
                    
                    # Write data to CSV file
                    self.writeFile.write(f"{pid.replace(',', ';')},{name},{description},{prof},"
                                       f"{hostProvince},{hostUniv},{language},{startDate},"
                                       f"{skill},{student_roles},{additional_info},{str(hehehe)}\n")
                    
                except Exception as e:
                    print(f"Error extracting project {i}: {e}")
                    continue
            
            return len(elements), curPID
            
        except Exception as e:
            print(f"Error in extract_project_details: {e}")
            return 0, 0
    
    def scrape_all_projects(self, output_filename='Mitacs_Dataset_2024.csv', max_pages=297):
        """
        Scrape all MITACS projects and save to CSV file
        
        Args:
            output_filename (str): Name of the output CSV file
            max_pages (int): Maximum number of pages to scrape (default: 297)
        """
        try:
            # Create and open the output file
            self.writeFile = open(output_filename, 'w', encoding="utf-8")
            
            # Write CSV header
            self.writeFile.write('Project ID,Name,Description,Faculty supervisor,Host Province,'
                               'Host Institution,Language,Preferred start date,Required Skills,'
                               'Student Roles,Additional Information,Student academic background\n')
            
            print(f"Starting to scrape MITACS projects...")
            print(f"Output file: {output_filename}")
            print(f"Max pages: {max_pages}")
            
            # Navigate to projects page
            self.navigate_to_projects_page()
            
            page_count = 0
            total_projects = 0
            
            while page_count <= max_pages:
                page_count += 1
                print(f"\nProcessing page {page_count}/{max_pages + 1}")
                
                # Wait for loading to complete
                self.wait_for_loading()
                
                # Extract project details from current page
                projects_on_page, last_pid = self.extract_project_details()
                total_projects += projects_on_page
                
                print(f"Page {page_count}: {projects_on_page} projects extracted, Last PID: {last_pid}")
                
                # Navigate to next page (except for the last page)
                if page_count <= max_pages:
                    try:
                        self.next_page()
                        time.sleep(0.5)  # Reduced wait for page transition
                    except Exception as e:
                        print(f"Error navigating to next page: {e}")
                        break
            
            print(f"\nData extraction complete!")
            print(f"Total pages processed: {page_count}")
            print(f"Total projects extracted: {total_projects}")
            print(f"Data saved to: {output_filename}")
            
        except Exception as e:
            print(f"Error during scraping: {e}")
            raise
        finally:
            if self.writeFile:
                self.writeFile.close()
    
    def filter_projects(self, input_file, output_file, host_keywords=None, skill_keywords=None):
        """
        Filter projects based on host institution and skill keywords
        
        Args:
            input_file (str): Input CSV file path
            output_file (str): Output CSV file path
            host_keywords (list): List of keywords to filter by host institution
            skill_keywords (list): List of keywords to filter by skills
        """
        try:
            import pandas as pd
            
            # Default keywords if not provided
            if host_keywords is None:
                host_keywords = ['mcgill', 'toronto', 'montreal', 'quebec']
            
            if skill_keywords is None:
                skill_keywords = ['machine learning', 'artificial intelligence', 'deep learning', 'nlp',
                                "computer vision", 'python', 'chatbot', 'cnn', 'neural network',
                                'natural language processing', 'data science', 'data engineering',
                                'data analytics', 'pandas']
            
            # Read the data
            data = pd.read_csv(input_file)
            print(f"Loaded {len(data)} projects from {input_file}")
            
            # Convert keywords to lowercase for case-insensitive matching
            lowercase_host_keywords = [keyword.lower() for keyword in host_keywords]
            lowercase_skill_keywords = [keyword.lower() for keyword in skill_keywords]
            
            # Filter by 'Host Institution' and 'Skills' columns
            filtered_data = data[
                data['Host Institution'].str.lower().str.contains('|'.join(lowercase_host_keywords), na=False) &
                data['Skills'].str.lower().str.contains('|'.join(lowercase_skill_keywords), na=False)
            ]
            
            print(f"Filtered to {len(filtered_data)} projects matching criteria")
            
            # Save filtered data
            filtered_data.to_csv(output_file, index=False)
            print(f"Filtered data saved to: {output_file}")
            
            return filtered_data
            
        except Exception as e:
            print(f"Error filtering projects: {e}")
            raise
    
    def close_driver(self):
        """Close the web driver"""
        if self.driver:
            self.driver.quit()
            print("Web driver closed")


def main():
    """Main function to run the scraper"""
    # Initialize the scraper with Chrome (default)
    scraper = MitacsProjectScraper(browser='chrome', headless=True)
    
    try:
        # Scrape all projects
        scraper.scrape_all_projects(
            output_filename='Mitacs_Dataset_2025.csv',
            max_pages=296  # Adjust based on current number of pages
        )
        
        # Optional: Filter projects based on keywords
        # scraper.filter_projects(
        #     input_file='Mitacs_Dataset_2024.csv',
        #     output_file='filtered_mitacs_projects.csv',
        #     host_keywords=['mcgill', 'toronto', 'montreal', 'quebec'],
        #     skill_keywords=['machine learning', 'python', 'data science']
        # )
        
    except Exception as e:
        print(f"Error in main execution: {e}")
    finally:
        scraper.close_driver()


if __name__ == "__main__":
    main()