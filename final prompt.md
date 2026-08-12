# VUP Project: ChickenBuy – Smart Inventory and Purchase Recommendation System

*Vibe Unified Process - Last Updated: 12/8/2026, 12:39:10*

---

## Inception Phase

### Vision Statement

For [owners and managers of small and medium-sized rotisserie chicken businesses],
Who [struggle to control inventory, food waste, and purchasing quantities based on actual sales and consumption],
The [ChickenBuy platform]
Is a [smart inventory and purchase recommendation system]
That [helps businesses track sales, inventory, food waste, and consumption patterns to recommend how much of each product should be purchased]
Unlike [manual inventory management using notebooks, spreadsheets, or memory],
We [provide a simple centralized system that uses sales, inventory, and waste data to help businesses make better purchasing decisions, reduce food waste, and avoid stockouts].

### Out of Scope

This project will NOT:

- Supplier price comparison.
- Supplier management.
- Managing supplier warehouses or inventory.
- Online payment processing.
- Physical product delivery and logistics.
- Financing or business credit.
- Automatic purchasing from suppliers.
- Advanced AI demand forecasting in the initial MVP.

### Financial Justification

Food waste and inefficient purchasing can directly reduce the profitability of rotisserie chicken businesses. Purchasing too much of a product can result in unnecessary waste, while purchasing too little of a popular product can cause stockouts and lost sales.

ChickenBuy can create financial value by helping business owners monitor sales, inventory, and food waste and use this information to make better purchasing decisions.

The main financial benefit for customers is reducing unnecessary purchases and food waste while maintaining sufficient inventory of the products that are most frequently consumed. The system can also help owners identify which chicken portions and other supplies have the highest demand.

The initial MVP will focus on solving this specific problem rather than implementing a complete procurement marketplace. By providing purchase recommendations based on historical sales, waste, and current inventory, ChickenBuy aims to help businesses reduce avoidable costs and improve inventory efficiency.

In the future, the system could generate revenue through a monthly subscription model for businesses that use the inventory management and purchase recommendation features.

### User Stories

1. As a pollería manager, I want to record a sale for a chicken product by quantity and date so that ChickenBuy can update inventory and maintain accurate sales history.
2. As a pollería manager, I want to record food waste by product, quantity, reason, and date so that ChickenBuy can maintain an accurate waste history and inventory.
3. As a purchasing manager, I want ChickenBuy to calculate a recommended purchase quantity using recent sales, recorded waste, and current inventory so that I can make purchasing decisions while reducing the risk of overstock and stockouts.
4. As an inventory manager, I want to view each product's current inventory and estimated days of stock remaining so that I can identify products at risk of stockout.

### Development Risks

1. Limited access to real sales, inventory, and food waste data from rotisserie chicken businesses.
2. Incorrect or incomplete data entry may affect the accuracy of purchase recommendations.
3. Different businesses may use different units of measurement for chicken portions and other supplies.
4. Insufficient historical data may limit the accuracy of purchase recommendations during the initial implementation.
5. The team may have limited knowledge of inventory management processes in rotisserie chicken businesses.
6. Incorrect purchase recommendations may negatively affect inventory levels, causing overstock, waste, or stockouts.

## Elaboration Phase I

### SMART User Stories

#### Story 1

**Story:** As a pollería manager, I want to record a sale for a chicken product by quantity and date so that ChickenBuy can update inventory and maintain accurate sales history.

**Given-When-Then Tests:**

**Test Case 1:**

Given
The pollería manager is authenticated and has permission to record sales.
A chicken product exists in the product catalog.
The product has 10 units available in inventory.
The sale quantity is 3 units.
The sale date is valid.

When
The manager records a sale of 3 units for the selected product.

Then
The sale is saved successfully.
The sale appears in the product's sales history.
The recorded sale contains the product, quantity, and sale date.
The product's inventory decreases from 10 to 7 units.


**Test Case 2:**

Given
The pollería manager is authenticated and has permission to record sales.
A chicken product exists in the product catalog.
The product has 2 units available in inventory.
The manager enters a sale quantity of 3 units.

When
The manager attempts to save the sale.

Then
The sale is rejected.
The product's inventory remains at 2 units.
The sale is not added to the sales history.
The system displays an insufficient-inventory message.


#### Story 2

**Story:** As a pollería manager, I want to record food waste by product, quantity, reason, and date so that ChickenBuy can maintain an accurate waste history and inventory.

**Given-When-Then Tests:**

**Test Case 1:**

Given
The pollería manager is authenticated and has permission to record food waste.
A product exists in the inventory.
The product has 10 units available in inventory.
The waste quantity is 2 units.
A valid waste reason and date are provided.

When
The manager records 2 units of food waste for the selected product.

Then
The waste record is saved successfully.
The waste record contains the product, quantity, reason, and date.
The waste appears in the product's waste history.
The product's inventory decreases from 10 to 8 units.


**Test Case 2:**

Given
The pollería manager is authenticated and has permission to record food waste.
A product exists in the inventory.
The product has 2 units available in inventory.
The manager enters a waste quantity of 3 units.

When
The manager attempts to save the waste record.

Then
The waste record is rejected.
The product's inventory remains at 2 units.
The waste is not added to the waste history.
The system displays an insufficient-inventory message.


#### Story 3

**Story:** As a purchasing manager, I want ChickenBuy to calculate a recommended purchase quantity using recent sales, recorded waste, and current inventory so that I can make purchasing decisions while reducing the risk of overstock and stockouts.

**Given-When-Then Tests:**

**Test Case 1:**

Given
The purchasing manager is authenticated and has permission to view purchase recommendations.
A product exists in the inventory.
The product has current inventory data.
The product has sufficient recent sales and food waste data for the recommendation.
The replenishment target is configured for the product.

When
The purchasing manager requests a purchase recommendation for the product.

Then
ChickenBuy calculates the recommended purchase quantity using the defined purchase recommendation formula.
The recommended quantity is displayed to the purchasing manager.
The recommendation includes the product and recommended quantity.
The recommended quantity is not negative.


**Test Case 2:**

Given
The purchasing manager is authenticated and has permission to view purchase recommendations.
A product exists in the inventory.
The product has insufficient historical sales data to calculate a reliable recommendation.

When
The purchasing manager requests a purchase recommendation for the product.

Then
ChickenBuy does not generate a purchase recommendation.
The system displays a message indicating that there is insufficient historical data.
No purchase is automatically created.


**Test Case 3:**

Given
The purchasing manager is authenticated and has permission to view purchase recommendations.
A product exists in the inventory.
The product has sufficient sales, waste, and inventory data.
The calculated purchase quantity is less than zero.

When
The purchasing manager requests a purchase recommendation for the product.

Then
ChickenBuy displays a recommended purchase quantity of 0.
The system does not display a negative purchase quantity.
No purchase is automatically created.


#### Story 4

**Story:** As an inventory manager, I want to view each product's current inventory and estimated days of stock remaining so that I can identify products at risk of stockout.

**Given-When-Then Tests:**

**Test Case 1:**

Given
The inventory manager is authenticated and has permission to view inventory.
A product exists in the inventory.
The product has 20 units available.
The product has sufficient historical sales data to calculate average daily consumption.

When
The inventory manager opens the inventory dashboard.

Then
The product's current inventory of 20 units is displayed.
The estimated days of stock remaining is displayed.
The estimated days of stock is calculated using the defined inventory calculation formula.
The product is identified as at risk of stockout if its estimated days of stock is below the configured threshold.


**Test Case 2:**

Given
The inventory manager is authenticated and has permission to view inventory.
A product exists in the inventory.
The product has 0 units available.

When
The inventory manager opens the inventory dashboard.

Then
The product displays 0 units available.
The product is identified as at risk of stockout.
The system does not display a negative inventory quantity.


**Test Case 3:**

Given
The inventory manager is authenticated and has permission to view inventory.
A product exists in the inventory.
The product has available inventory.
The product has insufficient historical sales data to calculate estimated days of stock.

When
The inventory manager opens the inventory dashboard.

Then
The current inventory quantity is displayed.
The estimated days of stock is displayed as unavailable.
The system does not generate an estimated number of days without sufficient data.


## Elaboration Phase II

### Framework Components

Controller: Receives user requests from the web interface, validates the request, and coordinates the appropriate application services. It handles operations such as recording sales, recording food waste, viewing inventory, and requesting purchase recommendations.

View / Presentation: Provides the web interface for the different user roles. It displays sales forms, waste registration forms, inventory information, stock alerts, and purchase recommendations. The interface only shows functions authorized for the logged-in user's role.

Security: Handles authentication and authorization. It verifies user credentials, manages authenticated sessions, and applies role-based access control for pollería managers, inventory managers, and purchasing managers.

Data Storage: Stores users, roles, products, inventory records, sales, food waste records, and historical data in a relational database. It provides controlled access to persistent data and maintains data consistency when inventory is updated.

Communications / API: Provides secure communication between the frontend and backend through REST API endpoints. It receives requests from the View, sends them to the appropriate Controller or service, and returns validated responses.

Inventory Service: Manages current inventory levels and inventory updates. It decreases inventory when sales or food waste are recorded and provides current stock information to authorized users.

Sales and Waste Service: Records sales and food waste events and maintains their historical records. It validates quantities and ensures that inventory cannot become negative.

Purchase Recommendation Service: Calculates the recommended purchase quantity using recent sales, recorded waste, current inventory, and the defined replenishment formula. It does not automatically place orders with suppliers.

Inventory Analysis Service: Calculates estimated days of stock remaining using current inventory and the defined average consumption formula. It identifies products that are at risk of stockout.

Validation and Error Handling: Validates input data such as product, quantity, date, and waste reason. It prevents invalid operations and returns clear error messages without modifying inventory when an operation fails.


### Scenarios

#### Scenario 1

**Name:** Record Product Sale

When a pollería manager records a product sale, the View sends the sale information to the API. The Controller verifies that the user is authenticated and authorized to record sales. The Sales and Waste Service validates the product, quantity, and sale date. The Inventory Service verifies that sufficient inventory is available. If the validation succeeds, the Data Storage component saves the sale and updates the product inventory in a consistent transaction. The API returns a success response, and the View displays the updated inventory and sale confirmation. If there is insufficient inventory or invalid data, the operation is rejected and the inventory remains unchanged.

#### Scenario 2

**Name:** Record Food Waste

When a pollería manager records food waste, the View sends the product, quantity, reason, and date to the API. The Controller verifies authentication and authorization. The Sales and Waste Service validates the waste information, while the Inventory Service verifies that sufficient inventory exists. If the data is valid, the Data Storage component saves the waste record and decreases the product inventory in the same transaction. The API returns a confirmation and the View displays the updated inventory. If the waste quantity exceeds available inventory or the input is invalid, the operation is rejected and no inventory changes are made.

#### Scenario 3

**Name:** Generate Purchase Recommendation

When a purchasing manager requests a purchase recommendation, the View sends the product request to the API. The Controller verifies authentication and purchasing permissions. The Purchase Recommendation Service retrieves recent sales, recorded waste, current inventory, and replenishment settings from the Data Storage component. The service validates that sufficient historical data is available and calculates the recommended purchase quantity using the defined MVP formula. The recommendation is returned through the API and displayed by the View. If there is insufficient historical data, the system does not generate a recommendation and displays an appropriate message. The system never automatically places an order with a supplier.

#### Scenario 4

**Name:** View Inventory and Stock Risk

When an inventory manager opens the inventory dashboard, the View requests inventory information through the API. The Controller verifies authentication and inventory-view permissions. The Data Storage component retrieves the current inventory and historical sales data. The Inventory Analysis Service calculates the estimated days of stock remaining using the defined formula and identifies products that are below the stock-risk threshold. The API returns the inventory information and stock alerts to the View. If there is insufficient historical sales data, the system displays the current inventory but marks the estimated days of stock as unavailable.

### Class Diagram

```mermaid
classDiagram

class User {
    +UUID id
    +String name
    +String email
    +String passwordHash
    +Role role
    +Boolean active
}

class Role {
    <<enumeration>>
    POLLERIA_MANAGER
    INVENTORY_MANAGER
    PURCHASING_MANAGER
}

class Product {
    +UUID id
    +String name
    +String unit
    +Boolean active
}

class Inventory {
    +UUID id
    +Decimal quantity
    +Decimal reorderThreshold
    +DateTime updatedAt
}

class Sale {
    +UUID id
    +Decimal quantity
    +Date saleDate
    +DateTime createdAt
}

class WasteRecord {
    +UUID id
    +Decimal quantity
    +String reason
    +Date wasteDate
    +DateTime createdAt
}

class PurchaseRecommendation {
    +UUID id
    +Decimal recommendedQuantity
    +Decimal currentInventory
    +Decimal averageDailyConsumption
    +DateTime generatedAt
    +String status
}

class ReplenishmentSetting {
    +UUID id
    +Decimal targetStockDays
    +Decimal stockRiskThreshold
}

class AuthenticationService {
    +authenticate(email, password)
    +validateSession()
}

class AuthorizationService {
    +hasPermission(user, action)
}

class InventoryService {
    +getInventory(productId)
    +decreaseInventory(productId, quantity)
    +getCurrentInventory(productId)
}

class SalesWasteService {
    +recordSale(productId, quantity, saleDate)
    +recordWaste(productId, quantity, reason, wasteDate)
    +getSalesHistory(productId)
    +getWasteHistory(productId)
}

class InventoryAnalysisService {
    +calculateAverageDailyConsumption(productId)
    +calculateDaysOfStock(productId)
    +identifyStockRisk(productId)
}

class PurchaseRecommendationService {
    +calculateRecommendation(productId)
    +validateHistoricalData(productId)
}

class UserController {
    +login()
}

class SalesController {
    +recordSale()
}

class WasteController {
    +recordWaste()
}

class InventoryController {
    +getInventoryDashboard()
}

class PurchaseController {
    +getPurchaseRecommendation()
}

User --> Role
Product "1" --> "1" Inventory
Product "1" --> "*" Sale
Product "1" --> "*" WasteRecord
Product "1" --> "*" PurchaseRecommendation
Product "1" --> "1" ReplenishmentSetting

Sale "*" --> "1" User : recordedBy
WasteRecord "*" --> "1" User : recordedBy
PurchaseRecommendation "*" --> "1" User : requestedBy

UserController --> AuthenticationService
SalesController --> AuthorizationService
WasteController --> AuthorizationService
InventoryController --> AuthorizationService
PurchaseController --> AuthorizationService

SalesController --> SalesWasteService
WasteController --> SalesWasteService
SalesController --> InventoryService
WasteController --> InventoryService

InventoryController --> InventoryService
InventoryController --> InventoryAnalysisService

PurchaseController --> PurchaseRecommendationService
PurchaseRecommendationService --> InventoryService
PurchaseRecommendationService --> SalesWasteService
PurchaseRecommendationService --> InventoryAnalysisService

InventoryAnalysisService --> InventoryService
InventoryAnalysisService --> SalesWasteService
PurchaseRecommendationService --> ReplenishmentSetting

```

### Sequence Diagram 1 - Sequence Diagram 1 — Record Product Sale

```mermaid
sequenceDiagram
    actor Manager as Pollería Manager
    participant View as Web View
    participant API as REST API
    participant Controller as Sales Controller
    participant Security as Security
    participant Sales as Sales & Waste Service
    participant Inventory as Inventory Service
    participant DB as Relational Database

    Manager->>View: Enter product, quantity and sale date
    View->>API: POST /sales
    API->>Security: Authenticate session and check permission
    Security-->>API: Authorization successful

    API->>Controller: Record sale request
    Controller->>Sales: Validate product, quantity and date
    Sales->>Inventory: Check available inventory
    Inventory->>DB: Get current inventory
    DB-->>Inventory: Return inventory quantity

    alt Sufficient inventory and valid data
        Inventory-->>Sales: Inventory available
        Sales->>DB: Begin transaction
        Sales->>DB: Save sale record
        Sales->>Inventory: Decrease inventory
        Inventory->>DB: Update inventory
        DB-->>Sales: Transaction committed
        Sales-->>Controller: Sale recorded successfully
        Controller-->>API: Success response
        API-->>View: Sale confirmation and updated inventory
        View-->>Manager: Display confirmation
    else Insufficient inventory or invalid data
        Inventory-->>Sales: Inventory unavailable
        Sales-->>Controller: Reject sale
        Controller-->>API: Error response
        API-->>View: Display error
        View-->>Manager: Show error message
    end

```

### Sequence Diagram 2 - Sequence Diagram 2  — Record Food Waste

```mermaid
sequenceDiagram
    actor Manager as Pollería Manager
    participant View as Web View
    participant API as REST API
    participant Controller as Waste Controller
    participant Security as Security
    participant Waste as Sales & Waste Service
    participant Inventory as Inventory Service
    participant DB as Relational Database

    Manager->>View: Enter product, quantity, reason and date
    View->>API: POST /waste
    API->>Security: Authenticate session and check permission
    Security-->>API: Authorization successful

    API->>Controller: Record waste request
    Controller->>Waste: Validate waste data
    Waste->>Inventory: Check available inventory
    Inventory->>DB: Get current inventory
    DB-->>Inventory: Return inventory quantity

    alt Sufficient inventory and valid data
        Inventory-->>Waste: Inventory available
        Waste->>DB: Begin transaction
        Waste->>DB: Save waste record
        Waste->>Inventory: Decrease inventory
        Inventory->>DB: Update inventory
        DB-->>Waste: Transaction committed
        Waste-->>Controller: Waste recorded successfully
        Controller-->>API: Success response
        API-->>View: Confirmation and updated inventory
        View-->>Manager: Display confirmation
    else Insufficient inventory or invalid data
        Inventory-->>Waste: Inventory unavailable
        Waste-->>Controller: Reject waste record
        Controller-->>API: Error response
        API-->>View: Display error
        View-->>Manager: Show error message
    end

```

### Sequence Diagram 3 - Sequence Diagram 3 — Generate Purchase Recommendation

```mermaid
sequenceDiagram
    actor Manager as Purchasing Manager
    participant View as Web View
    participant API as REST API
    participant Controller as Purchase Controller
    participant Security as Security
    participant Recommendation as Purchase Recommendation Service
    participant Analysis as Inventory Analysis Service
    participant Inventory as Inventory Service
    participant SalesWaste as Sales & Waste Service
    participant DB as Relational Database

    Manager->>View: Request purchase recommendation
    View->>API: GET /recommendations/{productId}
    API->>Security: Authenticate session and check purchasing permission
    Security-->>API: Authorization successful

    API->>Controller: Request recommendation
    Controller->>Recommendation: Calculate recommendation

    Recommendation->>DB: Retrieve recent sales and waste data
    DB-->>Recommendation: Sales and waste history

    Recommendation->>Inventory: Get current inventory
    Inventory->>DB: Retrieve inventory
    DB-->>Inventory: Current inventory
    Inventory-->>Recommendation: Current inventory quantity

    Recommendation->>Analysis: Calculate consumption data
    Analysis->>SalesWaste: Get recent sales history
    SalesWaste->>DB: Retrieve sales history
    DB-->>SalesWaste: Sales data
    SalesWaste-->>Analysis: Sales history
    Analysis-->>Recommendation: Average consumption

    Recommendation->>DB: Retrieve replenishment settings
    DB-->>Recommendation: Target stock settings

    alt Sufficient historical data
        Recommendation->>Recommendation: Apply MVP purchase formula
        Recommendation->>Recommendation: Ensure quantity is not negative
        Recommendation-->>Controller: Recommended quantity
        Controller-->>API: Recommendation response
        API-->>View: Display recommendation
        View-->>Manager: Show recommended purchase quantity
    else Insufficient historical data
        Recommendation-->>Controller: Recommendation unavailable
        Controller-->>API: Insufficient data response
        API-->>View: Display warning
        View-->>Manager: Show insufficient data message
    end

```

## Construction Phase

### C1 - Framework Architecture Prompt

```
Generate a lightweight project blueprint for my software project.
PROJECT: ChickenBuy – Smart Inventory and Purchase Recommendation System
FRAMEWORK: Python + Flask
PERSISTENT STORAGE: sqlite
AUTHENTICATION: multi
UI SCOPE: minimal
VISION: For [owners and managers of small and medium-sized rotisserie chicken businesses],
Who [struggle to control inventory, food waste, and purchasing quantities based on actual sales and consumption],
The [ChickenBuy platform]
Is a [smart inventory and purchase recommendation system]
That [helps businesses track sales, inventory, food waste, and consumption patterns to recommend how much of each product should be purchased]
Unlike [manual inventory management using notebooks, spreadsheets, or memory],
We [provide a simple centralized system that uses sales, inventory, and waste data to help businesses make better purchasing decisions, reduce food waste, and avoid stockouts].

USER STORIES:
1. As a pollería manager, I want to record a sale for a chicken product by quantity and date so that ChickenBuy can update inventory and maintain accurate sales history.
2. As a pollería manager, I want to record food waste by product, quantity, reason, and date so that ChickenBuy can maintain an accurate waste history and inventory.
3. As a purchasing manager, I want ChickenBuy to calculate a recommended purchase quantity using recent sales, recorded waste, and current inventory so that I can make purchasing decisions while reducing the risk of overstock and stockouts.
4. As an inventory manager, I want to view each product's current inventory and estimated days of stock remaining so that I can identify products at risk of stockout.

ARCHITECTURE SUMMARY FROM ELABORATION II:
Framework Components:
Controller: Receives user requests from the web interface, validates the request, and coordinates the appropriate application services. It handles operations such as recording sales, recording food waste, viewing inventory, and requesting purchase recommendations.

View / Presentation: Provides the web interface for the different user roles. It displays sales forms, waste registration forms, inventory information, stock alerts, and purchase recommendations. The interface only shows functions authorized for the logged-in user's role.

Security: Handles authentication and authorization. It verifies user credentials, manages authenticated sessions, and applies role-based access control for pollería managers, inventory managers, and purchasing managers.

Data Storage: Stores users, roles, products, inventory records, sales, food waste records, and historical data in a relational database. It provides controlled access to persistent data and maintains data consistency when inventory is updated.

Communications / API: Provides secure communication between the frontend and backend through REST API endpoints. It receives requests from the View, sends them to the appropriate Controller or service, and returns validated responses.

Inventory Service: Manages current inventory levels and inventory updates. It decreases inventory when sales or food waste are recorded and provides current stock information to authorized users.

Sales and Waste Service: Records sales and food waste events and maintains their historical records. It validates quantities and ensures that inventory cannot become negative.

Purchase Recommendation Service: Calculates the recommended purchase quantity using recent sales, recorded waste, current inventory, and the defined replenishment formula. It does not automatically place orders with suppliers.

Inventory Analysis Service: Calculates estimated days of stock remaining using current inventory and the defined average consumption formula. It identifies products that are at risk of stockout.

Validation and Error Handling: Validates input data such as product, quantity, date, and waste reason. It prevents invalid operations and returns clear error messages without modifying inventory when an operation fails.

Scenario Summary:
Record Product Sale: When a pollería manager records a product sale, the View sends the sale information to the API. The Controller verifies that the user is authenticated and authorized to record sales. The Sales and Waste
...[truncated]
Record Food Waste: When a pollería manager records food waste, the View sends the product, quantity, reason, and date to the API. The Controller verifies authentication and authorization. The Sales and Waste Service valid
...[truncated]
Generate Purchase Recommendation: When a purchasing manager requests a purchase recommendation, the View sends the product request to the API. The Controller verifies authentication and purchasing permissions. The Purchase Recommendatio
...[truncated]
View Inventory and Stock Risk: When an inventory manager opens the inventory dashboard, the View requests inventory information through the API. The Controller verifies authentication and inventory-view permissions. The Data Storage
...[truncated]

Class Diagram Summary:
Classes: User, Role, Product, Inventory, Sale, WasteRecord, PurchaseRecommendation, ReplenishmentSetting, AuthenticationService, AuthorizationService, InventoryService, SalesWasteService, InventoryAnalysisService, PurchaseRecommendationService, UserController, SalesController, WasteController, InventoryController, PurchaseController
Associations:
- User --> Role
- Product "1" --> "1" Inventory
- Product "1" --> "*" Sale
- Product "1" --> "*" WasteRecord
- Product "1" --> "*" PurchaseRecommendation
- Product "1" --> "1" ReplenishmentSetting
- Sale "*" --> "1" User : recordedBy
- WasteRecord "*" --> "1" User : recordedBy
- PurchaseRecommendation "*" --> "1" User : requestedBy
- UserController --> AuthenticationService
- SalesController --> AuthorizationService
- WasteController --> AuthorizationService

Sequence Diagram Summary:
Sequence Diagram 1 — Record Product Sale: Manager->>View: Enter product, quantity and sale date | View->>API: POST /sales | API->>Security: Authenticate session and check permission | Security-->>API: Authorization successful | API->>Controller: Record sale request
Sequence Diagram 2  — Record Food Waste: Manager->>View: Enter product, quantity, reason and date | View->>API: POST /waste | API->>Security: Authenticate session and check permission | Security-->>API: Authorization successful | API->>Controller: Record waste request
Sequence Diagram 3 — Generate Purchase Recommendation: Manager->>View: Request purchase recommendation | View->>API: GET /recommendations/{productId} | API->>Security: Authenticate session and check purchasing permission | Security-->>API: Authorization successful | API->>Controller: Request recommendation

========== CREATE PROJECT BLUEPRINT ==========
CRITICAL: Generate EXACTLY ONE file called plan.md that contains ALL of the following sections:
1. **Project Structure** - List all files and folders as simple paths.
2. **Implementation Checklist** - Use markdown checkboxes.
3. **User Story Mapping** - Show which stories map to which modules/files.
4. **Development Phases** - Break work into phases/milestones.
5. **Dependencies** - List what needs to be built first.
STRICTLY DO NOT:
- Generate any code
- Generate any class definitions
- Generate any method signatures
- Generate any pseudocode
- Generate any implementation details
- Create multiple files or separate documents
- Generate anything other than the single plan.md file
OUTPUT REQUIREMENT: Return ONLY the contents of plan.md as a single markdown document that I can copy and paste into my project. Keep it high-level and structural only.
```

### C1 - Framework Architecture (AI Response)

ChickenBuy – Project Blueprint
1. Project Structure
ChickenBuy/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   ├── sales_controller.py
│   │   ├── waste_controller.py
│   │   ├── inventory_controller.py
│   │   └── purchase_controller.py
│   ├── services/
│   │   ├── authentication_service.py
│   │   ├── authorization_service.py
│   │   ├── sales_waste_service.py
│   │   ├── inventory_service.py
│   │   ├── inventory_analysis_service.py
│   │   └── purchase_recommendation_service.py
│   ├── models/
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── product.py
│   │   ├── inventory.py
│   │   ├── sale.py
│   │   ├── waste_record.py
│   │   ├── purchase_recommendation.py
│   │   └── replenishment_setting.py
│   ├── repositories/
│   │   ├── user_repository.py
│   │   ├── product_repository.py
│   │   ├── inventory_repository.py
│   │   ├── sales_repository.py
│   │   ├── waste_repository.py
│   │   └── recommendation_repository.py
│   ├── api/
│   │   ├── auth_routes.py
│   │   ├── sales_routes.py
│   │   ├── waste_routes.py
│   │   ├── inventory_routes.py
│   │   └── purchase_routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── sales.html
│   │   ├── waste.html
│   │   ├── inventory.html
│   │   └── recommendations.html
│   └── static/
│       └── styles.css
├── database/
│   └── chickenbuy.sqlite
├── migrations/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── acceptance/
├── requirements.txt
├── .env.example
├── .gitignore
├── run.py
├── README.md
└── plan.md

2. Implementation Checklist
Project Foundation
 Establish the Flask application structure.
 Configure application environments.
 Configure SQLite persistent storage.
 Establish database migration management.
 Establish the REST API layer.
 Establish the minimal web presentation layer.
 Establish shared navigation and application layout.
 Establish environment and configuration management.
 Establish basic application logging.
 Establish centralized error handling.
Authentication and Authorization
 Establish user accounts and roles.
 Define pollería manager permissions.
 Define inventory manager permissions.
 Define purchasing manager permissions.
 Establish authenticated sessions.
 Establish role-based authorization.
 Protect API endpoints and application views.
 Prevent unauthorized access between role-specific functions.
 Establish secure handling of authentication configuration.
Core Data
 Define user and role data.
 Define product data.
 Define inventory data.
 Define sales history data.
 Define food waste history data.
 Define purchase recommendation data.
 Define replenishment settings.
 Establish relationships between core data entities.
 Establish data constraints required for inventory consistency.
 Establish migration and database initialization process.
Product and Inventory
 Establish the product catalog required by the MVP.
 Establish initial inventory records.
 Display current inventory quantities.
 Establish product measurement units.
 Establish inventory thresholds and replenishment settings.
 Prevent negative inventory states.
 Maintain consistent inventory data after inventory-changing events.
Sales
 Provide the sales registration interface.
 Allow authorized managers to record product, quantity, and date.
 Validate sale information.
 Record sales history.
 Update inventory after successful sales.
 Reject sales that exceed available inventory.
 Ensure rejected sales do not modify inventory or sales history.
 Associate sales records with the authenticated user.
 Verify the complete sales workflow against acceptance criteria.
Food Waste
 Provide the waste registration interface.
 Allow authorized managers to record product, quantity, reason, and date.
 Validate waste information.
 Record food waste history.
 Update inventory after successful waste registration.
 Reject waste quantities that exceed available inventory.
 Ensure rejected waste records do not modify inventory or waste history.
 Associate waste records with the authenticated user.
 Verify the complete waste workflow against acceptance criteria.
Inventory Analysis
 Provide the inventory dashboard.
 Display current inventory for each active product.
 Establish the average consumption calculation for the MVP.
 Establish the historical data sufficiency criteria.
 Calculate estimated days of stock when sufficient data exists.
 Identify products at risk of stockout.
 Establish the stock-risk threshold.
 Display unavailable analysis when historical data is insufficient.
 Prevent negative inventory values from being displayed.
Purchase Recommendations
 Provide the purchase recommendation interface.
 Establish the MVP purchase recommendation formula.
 Establish the historical data sufficiency criteria.
 Use recent sales data in recommendations.
 Use recorded waste data in recommendations.
 Use current inventory in recommendations.
 Use product replenishment settings.
 Generate non-negative purchase quantities.
 Return no recommendation when historical data is insufficient.
 Record recommendation history where required by the data model.
 Associate recommendations with the authenticated purchasing manager.
 Ensure recommendations never automatically create supplier orders.
API and Integration
 Establish API routes for authentication.
 Establish API routes for sales.
 Establish API routes for food waste.
 Establish API routes for inventory.
 Establish API routes for purchase recommendations.
 Establish consistent request and response conventions.
 Establish authentication and authorization enforcement at API boundaries.
 Establish validation and error response conventions.
 Ensure controllers coordinate services without containing business logic.
 Ensure services use the persistence layer through repositories.
 Ensure inventory-changing operations maintain transactional consistency.
Validation and Error Handling
 Validate product selection.
 Validate quantities.
 Validate measurement units.
 Validate dates.
 Validate waste reasons.
 Validate authenticated user context.
 Validate role permissions.
 Handle insufficient inventory.
 Handle insufficient historical data.
 Handle unavailable products.
 Handle inactive products.
 Provide clear user-facing validation errors.
 Ensure failed operations do not partially modify persistent data.
 Establish consistent API error responses.
Security
 Protect passwords using secure password hashing.
 Protect authenticated sessions.
 Enforce authorization independently of UI visibility.
 Protect state-changing requests against common web threats.
 Separate development and production security configuration.
 Keep secrets and credentials outside source control.
 Review authentication and authorization boundaries before deployment.
Testing
 Create acceptance tests for all four user stories.
 Create unit tests for inventory calculations.
 Create unit tests for consumption analysis.
 Create unit tests for purchase recommendations.
 Create integration tests for sales and inventory updates.
 Create integration tests for waste and inventory updates.
 Test role-based access.
 Test unauthorized access.
 Test insufficient inventory scenarios.
 Test zero and boundary quantities.
 Test invalid dates and product selections.
 Test insufficient historical data.
 Test zero inventory.
 Test non-negative recommendations.
 Test transaction rollback behavior.
 Test API validation and error responses.
 Test the four user stories against their acceptance criteria.
Deployment Readiness
 Establish separate development and production configuration.
 Establish production database location and backup strategy.
 Establish database migration process.
 Establish application logging.
 Establish health and basic operational checks.
 Establish secure production secret configuration.
 Document application startup and deployment requirements.
 Document SQLite backup and recovery procedures.
 Verify production configuration before release.
3. User Story Mapping
User Story	Primary Modules / Files
Story 1 – Record Product Sale	sales_controller.py, sales_waste_service.py, inventory_service.py, sale.py, inventory.py, sales_repository.py, inventory_repository.py, sales_routes.py, sales.html
Story 2 – Record Food Waste	waste_controller.py, sales_waste_service.py, inventory_service.py, waste_record.py, inventory.py, waste_repository.py, inventory_repository.py, waste_routes.py, waste.html
Story 3 – Purchase Recommendation	purchase_controller.py, purchase_recommendation_service.py, inventory_analysis_service.py, purchase_recommendation.py, replenishment_setting.py, recommendation_repository.py, purchase_routes.py, recommendations.html
Story 4 – Inventory and Stock Risk	inventory_controller.py, inventory_service.py, inventory_analysis_service.py, inventory.py, inventory_repository.py, sales_repository.py, inventory_routes.py, inventory.html
Cross-Cutting Mapping
Concern	Modules / Files
Authentication	auth_controller.py, authentication_service.py, user.py, role.py, user_repository.py, auth_routes.py, login.html
Authorization	authorization_service.py, role definitions, controllers, API routes
Persistence	database/chickenbuy.sqlite, migrations/, models, repositories
API	api/, controllers, services
Presentation	templates/, static/styles.css
Configuration	config.py, .env.example
Error Handling	API layer, controllers, validation boundaries
Testing	tests/unit/, tests/integration/, tests/acceptance/
Deployment	configuration, database migration process, logging, documentation
4. Development Phases
Phase 1 – Architecture and Project Foundation

Milestone: The project structure, application configuration, persistence foundation, and API boundaries are established.

Establish the Flask project structure.
Establish application configuration.
Establish SQLite persistence.
Establish database migrations.
Establish core data relationships.
Establish API boundaries.
Establish the minimal presentation structure.
Establish logging and centralized error handling.
Confirm architectural boundaries between controllers, services, repositories, and presentation.
Phase 2 – Security and Access Control

Milestone: Users can authenticate and access only functionality permitted by their roles.

Establish users and roles.
Establish authentication.
Establish sessions.
Establish role-based authorization.
Protect API endpoints.
Protect role-specific views.
Test authorized and unauthorized access.
Phase 3 – Product and Inventory Foundation

Milestone: Products and their current inventory can be represented consistently.

Establish product catalog.
Establish product units.
Establish inventory records.
Establish replenishment and stock-risk settings.
Establish inventory consistency rules.
Establish the inventory presentation foundation.
Phase 4 – Sales and Inventory Updates

Milestone: Authorized managers can record sales while maintaining consistent inventory.

Establish sales workflow.
Establish sales validation.
Connect sales with inventory updates.
Maintain sales history.
Handle insufficient inventory.
Verify transactional consistency.
Complete acceptance and integration testing for Story 1.
Phase 5 – Food Waste and Inventory Updates

Milestone: Authorized managers can record food waste while maintaining consistent inventory.

Establish waste workflow.
Establish waste validation.
Establish waste history.
Connect waste with inventory updates.
Handle insufficient inventory.
Verify transactional consistency.
Complete acceptance and integration testing for Story 2.
Phase 6 – Inventory Analysis

Milestone: Inventory managers can understand stock levels and stockout risk.

Establish consumption analysis rules.
Establish historical data sufficiency rules.
Establish days-of-stock calculation.
Establish stock-risk thresholds.
Establish inventory dashboard information.
Handle unavailable analysis.
Complete acceptance and integration testing for Story 4.
Phase 7 – Purchase Recommendations

Milestone: Purchasing managers receive controlled, explainable purchase recommendations.

Establish replenishment settings.
Establish and document the MVP recommendation formula.
Establish historical data sufficiency rules.
Integrate sales, waste, inventory, and consumption information.
Generate recommendations.
Prevent negative recommendation values.
Handle insufficient historical data.
Preserve recommendation history where required.
Confirm that recommendations do not create supplier orders.
Complete acceptance and integration testing for Story 3.
Phase 8 – Quality and Integration

Milestone: All MVP workflows operate consistently across the application.

Complete unit testing.
Complete integration testing.
Complete acceptance testing.
Test role boundaries.
Test transaction consistency.
Test invalid inputs.
Test boundary quantities.
Test insufficient historical data.
Test zero inventory.
Test stock-risk behavior.
Test recommendation behavior.
Review all four user stories against their acceptance criteria.
Phase 9 – Deployment Readiness

Milestone: The MVP is ready for controlled deployment.

Review production configuration.
Verify database migration process.
Verify SQLite backup and recovery process.
Verify application logging.
Verify security configuration.
Verify secret management.
Verify startup and deployment documentation.
Perform final regression testing.
Conduct controlled MVP release.
5. Dependencies
Foundation Dependencies
Flask application structure
Application configuration
SQLite persistence
Database migrations
Core data entities and relationships
API boundaries
Minimal UI structure
Centralized validation and error handling
Security Dependencies
User and role data
Authentication
Session management
Authorization
Protected API and UI boundaries
Business Function Dependencies
Product data
Product units
Inventory data
Inventory consistency rules
Sales and waste historical data
Replenishment settings
Consumption analysis rules
Purchase recommendation rules
Testing Dependencies
Persistence must exist before integration testing.
Authentication and authorization must exist before protected workflow testing.
Product and inventory data must exist before sales and waste workflows can be validated.
Sales and waste data must exist before consumption analysis can be validated.
Consumption analysis must be established before days-of-stock behavior can be validated.
Sales, waste, inventory, and replenishment settings must exist before purchase recommendations can be validated.
Stable acceptance criteria must exist before final acceptance testing.
Deployment Dependencies
Production configuration
Database migration process
Database backup and recovery process
Secure secret configuration
Application logging
Deployment and startup documentation
Regression test completion
MVP Dependency Flow
Architecture & Foundation
          ↓
Configuration + Database + Migrations
          ↓
Core Data + API Boundaries
          ↓
Authentication + Authorization
          ↓
Product + Inventory
          ↓
     ┌────┴────┐
     ↓         ↓
   Sales     Food Waste
     └────┬────┘
          ↓
 Inventory Analysis
          ↓
Purchase Recommendations
          ↓
Integration + Acceptance Testing
          ↓
Security + Deployment Readiness
          ↓
       MVP Release

Architectural Revision Priorities

Before implementation begins, the following decisions must be finalized:

 Define the exact MVP formula for average daily consumption.
 Define the exact MVP formula for purchase recommendations.
 Define the minimum historical data required for reliable calculations.
 Define the measurement-unit policy for products.
 Define the stock-risk threshold and whether it is configurable per product.
 Define whether recommendations are persisted as historical records or calculated only on demand.
 Define the exact permission matrix for each role.
 Define transaction boundaries for inventory-changing operations.
 Define the API request and response conventions.
 Define database migration and backup expectations for SQLite.
 Define the production deployment model and expected workload.
 Confirm that the MVP remains limited to recommendations and does not implement supplier purchasing.

### C2 - Application Generation Prompt

```
PROJECT: ChickenBuy – Smart Inventory and Purchase Recommendation System

TECHNOLOGY:
- Language: Python 3
- Framework: Flask
- Database: SQLite
- ORM: SQLAlchemy
- Authentication: Session-based authentication
- Authorization: Role-based access control (RBAC)
- API: RESTful HTTP endpoints
- UI: Minimal server-rendered HTML with Jinja2
- Testing: pytest + Flask test client
- Configuration: Environment variables with sensible development defaults

==================================================
1. PROJECT VISION
==================================================

ChickenBuy is a smart inventory and purchase recommendation system designed for owners and managers of small and medium-sized rotisserie chicken businesses (pollerías).

Target users:
- Pollería managers
- Inventory managers
- Purchasing managers

Problem:
These businesses often struggle to control inventory, food waste, and purchasing quantities based on actual sales and consumption. Manual methods such as notebooks, spreadsheets, or memory can lead to:
- Overstock
- Stockouts
- Excessive food waste
- Inaccurate inventory
- Poor purchasing decisions

Solution:
ChickenBuy provides a simple centralized system that records sales, food waste, inventory levels, and consumption history, then uses this information to calculate:
- Current inventory
- Average consumption
- Estimated days of stock remaining
- Stockout risk
- Recommended purchase quantity

The system does NOT automatically place supplier orders.

==================================================
2. CORE USER STORIES
==================================================

USER STORY 1 — Record Product Sale

As a pollería manager,
I want to record a sale for a chicken product by quantity and date,
so that ChickenBuy updates inventory and maintains an accurate sales history.

Acceptance criteria:

Test 1.1 — Successful sale
Given an authenticated user with the POLLERIA_MANAGER role,
and a product exists,
and the product has sufficient inventory,
when the manager records a valid sale with product, quantity, and date,
then the sale is stored,
and the inventory is decreased by the sold quantity,
and the sale appears in the sales history.

Test 1.2 — Insufficient inventory
Given an authenticated POLLERIA_MANAGER,
and the requested sale quantity is greater than the current inventory,
when the manager records the sale,
then the operation is rejected,
and no sale is stored,
and inventory remains unchanged,
and a clear validation error is returned.

Test 1.3 — Invalid quantity
Given an authenticated POLLERIA_MANAGER,
when the manager submits a sale with zero, negative, missing, or invalid quantity,
then the operation is rejected,
and inventory remains unchanged,
and a clear validation error is returned.

Test 1.4 — Unauthorized user
Given an authenticated user without permission to record sales,
when that user attempts to create a sale,
then the API rejects the request with an authorization error,
and inventory remains unchanged.

==================================================
USER STORY 2 — Record Food Waste
==================================================

As a pollería manager,
I want to record food waste by product, quantity, reason, and date,
so that ChickenBuy maintains an accurate waste history and inventory.

Acceptance criteria:

Test 2.1 — Successful waste registration
Given an authenticated POLLERIA_MANAGER,
and a product exists,
and sufficient inventory exists,
when the manager records valid waste information,
then a waste record is stored,
and inventory is decreased by the wasted quantity,
and the waste history contains the new record.

Test 2.2 — Insufficient inventory
Given an authenticated POLLERIA_MANAGER,
and the waste quantity is greater than current inventory,
when the manager submits the waste record,
then the operation is rejected,
and no waste record is stored,
and inventory remains unchanged.

Test 2.3 — Invalid waste data
Given an authenticated POLLERIA_MANAGER,
when the manager submits zero or negative quantity, an invalid product, a missing reason, or an invalid date,
then the operation is rejected,
and inventory remains unchanged.

Test 2.4 — Unauthorized user
Given an authenticated user without permission to record waste,
when that user attempts to create a waste record,
then the request is rejected with an authorization error,
and no data is modified.

==================================================
USER STORY 3 — Generate Purchase Recommendation
==================================================

As a purchasing manager,
I want ChickenBuy to calculate a recommended purchase quantity using recent sales, recorded waste, and current inventory,
so that I can make purchasing decisions while reducing the risk of overstock and stockouts.

Business rule:

The recommendation must use historical consumption derived from BOTH sales and food waste.

Define:

daily_consumption =
    (sales_quantity + waste_quantity) / number_of_days_in_analysis_period

estimated_days_of_stock =
    current_inventory / daily_consumption

recommended_purchase_quantity =
    max(
        0,
        (daily_consumption × replenishment_days + safety_stock) - current_inventory
    )

Where:
- sales_quantity = total quantity sold during the analysis period
- waste_quantity = total quantity wasted during the analysis period
- number_of_days_in_analysis_period = configured analysis period
- replenishment_days = configured replenishment/lead-time value
- safety_stock = configured safety stock quantity
- current_inventory = current product inventory

The system must never recommend a negative purchase quantity.

If daily consumption is zero:
- estimated days of stock should be represented as unavailable/infinite rather than causing a division-by-zero error.
- recommended purchase quantity should be 0 unless the business configuration explicitly requires a minimum stock level.

The exact formula must be centralized in the Purchase Recommendation Service and covered by unit tests.

Acceptance criteria:

Test 3.1 — Recommendation with historical consumption
Given an authenticated PURCHASING_MANAGER,
and a product has sales history,
and the product has waste history,
and the product has current inventory,
and replenishment settings exist,
when the purchasing manager requests a recommendation,
then ChickenBuy calculates the recommendation using both sales and waste,
and returns the calculated recommended quantity,
and does not modify inventory.

Test 3.2 — Recommendation when inventory is sufficient
Given consumption data exists,
and current inventory is greater than or equal to the calculated target stock,
when a recommendation is requested,
then the recommended purchase quantity is 0.

Test 3.3 — Recommendation when inventory is insufficient
Given valid consumption data,
and current inventory is below the calculated target stock,
when a recommendation is requested,
then the recommended purchase quantity is greater than 0,
and the quantity is calculated according to the defined formula.

Test 3.4 — No consumption history
Given a product has no sales and no waste during the analysis period,
when a recommendation is requested,
then the system must not fail,
and it must return a safe recommendation of 0 unless configured minimum stock requires otherwise.

Test 3.5 — Recommendation does not modify inventory
Given a valid product and recommendation,
when the recommendation is generated,
then inventory must remain unchanged.

Test 3.6 — Unauthorized user
Given an authenticated user without purchasing permission,
when the user requests a purchase recommendation,
then the request is rejected with an authorization error.

==================================================
USER STORY 4 — View Inventory and Stock Risk
==================================================

As an inventory manager,
I want to view each product's current inventory and estimated days of stock remaining,
so that I can identify products at risk of stockout.

Business rules:

daily_consumption =
    (sales_quantity + waste_quantity) / number_of_days_in_analysis_period

estimated_days_of_stock =
    current_inventory / daily_consumption

The system must identify stockout risk according to a configurable threshold.

For example:
- CRITICAL: current inventory is 0
- AT_RISK: estimated days of stock is less than or equal to the configured threshold
- HEALTHY: estimated days of stock is greater than the configured threshold

The threshold must not be hardcoded in controllers.

Acceptance criteria:

Test 4.1 — Display current inventory
Given an authenticated INVENTORY_MANAGER,
when the inventory dashboard is requested,
then each product's current inventory is displayed.

Test 4.2 — Calculate days of stock
Given a product has current inventory and historical consumption,
when the inventory dashboard is requested,
then ChickenBuy calculates estimated days of stock using the defined formula.

Test 4.3 — Zero consumption
Given a product has inventory but no consumption during the analysis period,
when the dashboard is requested,
then the system does not cause a division-by-zero error,
and the days-of-stock value is represented appropriately as unavailable/infinite.

Test 4.4 — Stockout risk
Given a product has estimated days of stock below the configured threshold,
when the inventory dashboard is requested,
then the product is identified as AT_RISK.

Test 4.5 — Zero inventory
Given a product has zero inventory,
when the inventory dashboard is requested,
then the product is identified as CRITICAL.

Test 4.6 — Unauthorized user
Given an authenticated user without inventory-view permission,
when the inventory dashboard is requested,
then the request is rejected with an authorization error.

==================================================
3. USER ROLES AND AUTHORIZATION
==================================================

Implement role-based access control.

Roles:

1. POLLERIA_MANAGER
   - Record sales
   - Record food waste
   - View relevant inventory information

2. INVENTORY_MANAGER
   - View inventory
   - View stock levels
   - View stockout risk
   - View inventory analysis

3. PURCHASING_MANAGER
   - View products relevant to purchasing
   - Request purchase recommendations
   - View purchase recommendations

Authentication requirements:
- Users must authenticate before accessing protected functionality.
- Passwords must never be stored in plaintext.
- Use secure password hashing.
- Use Flask session authentication.
- Unauthenticated requests to protected resources must be rejected or redirected appropriately.
- Authorization must be enforced server-side, not only through UI visibility.
- A user must not gain permissions by manipulating request parameters.

==================================================
4. ARCHITECTURE
==================================================

Use a layered architecture based on the following components:

CONTROLLERS
Responsible for:
- Receiving HTTP/API requests
- Validating request-level input
- Checking authentication/authorization
- Calling application services
- Returning appropriate HTTP responses or rendered views

SERVICES
Responsible for business rules and application logic.

Required services:
- AuthenticationService
- AuthorizationService
- InventoryService
- SalesWasteService
- InventoryAnalysisService
- PurchaseRecommendationService

REPOSITORIES
Responsible for database access and persistence operations.

MODELS
Represent persistent domain entities.

VIEW
Minimal Jinja2 interface for:
- Login
- Sales
- Waste
- Inventory
- Purchase recommendations

API
Provide REST endpoints between the frontend and backend.

DATABASE
SQLite with relational integrity and transactional updates.

IMPORTANT:
Do not place business calculations inside controllers or templates.

==================================================
5. DOMAIN ENTITIES
==================================================

Implement the following entities:

User
- id
- role
- authentication-related information
- created information as appropriate

Role
- supported application roles

Product
- id
- name
- relevant product information

Inventory
- product relationship
- current quantity

Sale
- product
- quantity
- sale date
- user who recorded it

WasteRecord
- product
- quantity
- waste reason
- waste date
- user who recorded it

PurchaseRecommendation
- product
- recommended quantity
- calculation date
- requested by user
- relevant calculation data required for historical traceability

ReplenishmentSetting
- product
- analysis period
- replenishment/lead-time days
- safety stock
- stockout threshold
- other configuration required by the defined business rules

Relationships must maintain referential integrity.

Each product must have one current inventory record and one replenishment configuration.

==================================================
6. REQUIRED PROJECT STRUCTURE
==================================================

ChickenBuy/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── product.py
│   │   ├── inventory.py
│   │   ├── sale.py
│   │   ├── waste_record.py
│   │   ├── replenishment_setting.py
│   │   └── purchase_recommendation.py
│   ├── repositories/
│   │   ├── user_repository.py
│   │   ├── product_repository.py
│   │   ├── inventory_repository.py
│   │   ├── sales_repository.py
│   │   ├── waste_repository.py
│   │   ├── recommendation_repository.py
│   │   └── replenishment_repository.py
│   ├── services/
│   │   ├── authentication_service.py
│   │   ├── authorization_service.py
│   │   ├── inventory_service.py
│   │   ├── sales_waste_service.py
│   │   ├── inventory_analysis_service.py
│   │   └── purchase_recommendation_service.py
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   ├── sales_controller.py
│   │   ├── waste_controller.py
│   │   ├── inventory_controller.py
│   │   └── purchase_controller.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── sales.html
│   │   ├── waste.html
│   │   ├── inventory.html
│   │   └── recommendations.html
│   └── static/
│       └── styles.css
├── tests/
│   ├── conftest.py
│   ├── test_authentication.py
│   ├── test_authorization.py
│   ├── test_sales.py
│   ├── test_waste.py
│   ├── test_inventory.py
│   ├── test_inventory_analysis.py
│   └── test_recommendations.py
├── seed.py
├── run.py
├── requirements.txt
├── .env.example
└── README.md

You may add small supporting files if genuinely required by the architecture, but do not unnecessarily change the structure.

==================================================
7. API REQUIREMENTS
==================================================

Implement REST endpoints corresponding to the main use cases.

At minimum:

Authentication:
POST /login
POST /logout

Sales:
POST /sales

Waste:
POST /waste

Inventory:
GET /inventory

Purchase recommendations:
GET /recommendations/<product_id>

The API must:
- Validate input
- Authenticate protected requests
- Enforce role permissions
- Return appropriate HTTP status codes
- Return clear error responses
- Never expose passwords or sensitive authentication information
- Avoid modifying data when validation fails

Use consistent JSON responses for API endpoints.

==================================================
8. DATA CONSISTENCY AND TRANSACTIONS
==================================================

Inventory updates are critical.

When recording a sale:
1. Validate the request.
2. Verify authorization.
3. Verify the product exists.
4. Verify sufficient inventory.
5. Persist the sale and inventory change as one atomic transaction.

When recording waste:
1. Validate the request.
2. Verify authorization.
3. Verify the product exists.
4. Verify sufficient inventory.
5. Persist the waste record and inventory change as one atomic transaction.

If any part of the operation fails:
- The entire operation must be rolled back.
- Inventory must not be partially modified.
- No incomplete sale or waste record may remain.

Inventory must never become negative.

==================================================
9. VALIDATION REQUIREMENTS
==================================================

Validate at minimum:

Product:
- Must exist
- Must be valid for the operation

Quantity:
- Required
- Numeric
- Greater than zero
- Must not allow negative values

Dates:
- Required where applicable
- Must be valid dates
- Must follow a consistent format

Waste reason:
- Required
- Must not be empty

Replenishment settings:
- Analysis period must be positive
- Replenishment days must be non-negative
- Safety stock must be non-negative
- Stockout threshold must be non-negative

Invalid input must produce a clear error without modifying persistent data.

==================================================
10. ERROR HANDLING
==================================================

Handle at minimum:

- Unauthenticated requests
- Unauthorized requests
- Invalid credentials
- Missing resources
- Invalid product IDs
- Invalid quantities
- Insufficient inventory
- Invalid dates
- Missing waste reasons
- Missing replenishment configuration
- Database errors
- Transaction failures
- Invalid recommendation requests
- Division by zero / zero consumption

Do not expose stack traces, database internals, passwords, or sensitive information to users in production responses.

==================================================
11. TESTING REQUIREMENTS
==================================================

Use pytest.

Tests must cover:

AUTHENTICATION
- Successful login
- Invalid password
- Unknown user
- Logout
- Protected endpoint without authentication

AUTHORIZATION
- POLLERIA_MANAGER can record sales
- POLLERIA_MANAGER can record waste
- INVENTORY_MANAGER can view inventory
- PURCHASING_MANAGER can request recommendations
- Unauthorized roles are rejected

SALES
- Valid sale
- Inventory decreases correctly
- Sale history is persisted
- Insufficient inventory is rejected
- Invalid quantity is rejected
- Inventory does not change after failed sale
- Unauthorized request is rejected

WASTE
- Valid waste registration
- Inventory decreases correctly
- Waste history is persisted
- Insufficient inventory is rejected
- Invalid quantity is rejected
- Missing reason is rejected
- Inventory does not change after failed waste registration
- Unauthorized request is rejected

INVENTORY ANALYSIS
- Current inventory is returned
- Average consumption is calculated correctly
- Days of stock is calculated correctly
- Zero consumption does not cause division by zero
- Zero inventory is classified as CRITICAL
- Low days of stock is classified as AT_RISK
- Healthy stock is classified as HEALTHY

PURCHASE RECOMMENDATIONS
- Recommendation uses sales
- Recommendation uses waste
- Recommendation uses current inventory
- Recommendation uses replenishment settings
- Recommendation follows the defined formula
- Recommendation cannot be negative
- Zero consumption is handled safely
- Sufficient inventory produces zero purchase quantity
- Insufficient inventory produces a positive recommendation
- Generating a recommendation does not modify inventory
- Recommendation history is persisted when applicable
- Unauthorized requests are rejected

DATABASE / TRANSACTION TESTS
- Sale + inventory update are atomic
- Waste + inventory update are atomic
- Failed transaction rolls back
- Inventory can never become negative

==================================================
12. TEST DATA / FIXTURES
==================================================

Create reusable pytest fixtures for:

- Application
- Test database
- Authenticated client
- POLLERIA_MANAGER user
- INVENTORY_MANAGER user
- PURCHASING_MANAGER user
- Product
- Inventory
- Replenishment settings
- Sales history
- Waste history

Tests must be isolated and must not depend on execution order.

Use a separate test database/configuration.

==================================================
13. SEED DATA
==================================================

Provide seed.py with representative development data:

Users:
- One pollería manager
- One inventory manager
- One purchasing manager

Products:
- At least several representative pollería products

Each product should have:
- Inventory
- Replenishment settings
- Optional historical sales
- Optional historical waste

The seed process must be safe for development use and must not contain real credentials.

==================================================
14. CONFIGURATION AND SECURITY
==================================================

Use environment-based configuration where appropriate.

Provide:
.env.example

Do not hardcode:
- Production secrets
- Passwords
- Secret keys
- Sensitive credentials

Use secure password hashing.

Use a strong application secret in production.

Development defaults may be provided where appropriate, but production configuration must be clearly separated.

==================================================
15. UI REQUIREMENTS
==================================================

Keep the UI minimal.

Required pages:
- Login
- Sales registration
- Waste registration
- Inventory dashboard
- Purchase recommendations

The UI must:
- Display only relevant functionality to the authenticated role
- Show validation errors clearly
- Show successful operations clearly
- Display current inventory
- Display stock risk
- Display estimated days of stock
- Display purchase recommendations

Do not build a complex frontend framework.

==================================================
16. README REQUIREMENTS
==================================================

README.md must explain:

- Project purpose
- Architecture overview
- Requirements
- Installation
- Environment configuration
- Database setup
- Seed data
- How to run the Flask application
- How to execute tests
- Available roles
- Main API endpoints
- Main business formulas
- Important assumptions

==================================================
17. IMPLEMENTATION CHECKLIST
==================================================

Before considering the implementation complete, verify:

[ ] Flask application starts successfully
[ ] SQLite database initializes correctly
[ ] All required models exist
[ ] Relationships are configured correctly
[ ] Authentication works
[ ] Passwords are securely hashed
[ ] Role-based authorization works
[ ] Sales can be recorded
[ ] Sales update inventory atomically
[ ] Waste can be recorded
[ ] Waste updates inventory atomically
[ ] Inventory cannot become negative
[ ] Inventory dashboard works
[ ] Days-of-stock calculation works
[ ] Stockout risk classification works
[ ] Purchase recommendation calculation works
[ ] Sales and waste are both included in consumption
[ ] Recommendation cannot be negative
[ ] Zero-consumption cases are handled
[ ] API endpoints return appropriate responses
[ ] Validation errors are handled
[ ] Database failures are handled safely
[ ] Transactions roll back correctly
[ ] Seed data works
[ ] Tests pass
[ ] README is complete
[ ] No production secrets are hardcoded

==================================================
18. IMPLEMENTATION RULES
==================================================

Generate COMPLETE, RUNNABLE, PRODUCTION-READY implementation code based on this specification.

You must:

1. Implement all required files.
2. Implement all required classes.
3. Implement all required methods and application logic.
4. Implement the database models and relationships.
5. Implement authentication and RBAC.
6. Implement repositories.
7. Implement services.
8. Implement controllers/API endpoints.
9. Implement the minimal HTML interface.
10. Implement validation and error handling.
11. Implement transactions for inventory-changing operations.
12. Implement all tests described above.
13. Implement seed.py.
14. Implement requirements.txt.
15. Implement .env.example.
16. Implement README.md.

IMPORTANT ARCHITECTURAL RULES:

- Keep controllers thin.
- Keep business logic inside services.
- Keep persistence logic inside repositories.
- Keep database structure inside models.
- Do not put business calculations in templates.
- Do not duplicate the purchase recommendation formula.
- Do not duplicate inventory analysis calculations unnecessarily.
- Do not allow unauthorized users to bypass permissions through direct API requests.
- Do not allow inventory to become negative.
- Do not modify inventory when validation or authorization fails.
- Use database transactions for operations that modify multiple related records.
- Handle zero consumption safely.
- Keep recommendation generation separate from actual purchasing.
- The system only recommends quantities; it does not place supplier orders.

==================================================
19. OUTPUT FORMAT
==================================================

Return the implementation organized strictly by file.

For every file, use this format:

===== path/to/file.py =====

```python
<complete file contents>
For HTML:

===== path/to/template.html =====

<complete file contents>

For CSS:

===== path/to/styles.css =====

<complete file contents>

For Markdown:

===== README.md =====

<complete file contents>

Do not omit required files.

Do not use placeholders such as:

TODO
"implement this"
"..."
"same as above"
"omitted for brevity"
Every required file must contain complete runnable content.

After all files have been provided, include a short section titled:

===== VERIFICATION =====

This section must contain only:

How to install dependencies
How to initialize/seed the database
How to run the application
How to run the tests
Do not provide additional explanations outside the requested file-by-file implementation.

==================================================
20. QUALITY REQUIREMENT
The final result must be internally consistent.

Before producing the answer, mentally verify that:

Imports match the generated file structure.
Models match repository usage.
Repositories match service usage.
Services match controller usage.
Routes match frontend forms and API calls.
Authentication matches authorization.
Database relationships are consistent.
Tests match the actual implementation.
Seed data matches the models.
Configuration matches the application factory.
The application can be started using the documented commands.
The tests can run using the documented commands.
All user stories and acceptance tests are covered.
Do not invent unrelated features.

Prioritize correctness, maintainability, testability, security, and consistency with this specification.


```

### C3 - Test Plan Prompt

```
# Construction Phase III – Manual Test Plan

Create a comprehensive manual test plan for the following application.

PROJECT: ChickenBuy – Smart Inventory and Purchase Recommendation System

The test plan must be based on the application's implemented functionality, the user stories, acceptance criteria, business rules, roles, validation rules, error handling, and API/UI behavior described below.

IMPORTANT:
The application implementation/code is provided automatically with this prompt. Use the actual implementation as the primary reference when determining how testers should execute each test.

==================================================

1. PROJECT VISION
   ==================================================

ChickenBuy is a smart inventory and purchase recommendation system for small and medium-sized rotisserie chicken businesses (pollerías).

The system allows authorized users to:

* Record product sales.
* Record food waste.
* View current inventory.
* Calculate average daily consumption.
* Calculate estimated days of stock.
* Identify stockout risk.
* Generate purchase recommendations.

The system does NOT automatically place supplier orders.

==================================================
2. USER ROLES
=============

The application has three roles:

POLLERIA_MANAGER:

* Record sales.
* Record food waste.
* View relevant inventory information.

INVENTORY_MANAGER:

* View inventory.
* View stock levels.
* View stockout risk.
* View inventory analysis.

PURCHASING_MANAGER:

* View products relevant to purchasing.
* Request purchase recommendations.
* View purchase recommendations.

Authentication requirements:

* Protected functionality requires authentication.
* Passwords must not be exposed in the UI or API responses.
* Unauthorized users must not access restricted functionality.
* Authorization must be enforced server-side.
* Direct API requests must not bypass role permissions.

==================================================
3. USER STORY 1 – RECORD PRODUCT SALE
=====================================

User Story:

As a pollería manager,
I want to record a sale for a chicken product by quantity and date,
so that ChickenBuy updates inventory and maintains an accurate sales history.

Acceptance criteria:

TC-SALE-001 – Successful sale

Given:

* An authenticated POLLERIA_MANAGER.
* An active product exists.
* The product has sufficient inventory.
* A valid positive quantity is provided.
* A valid sale date is provided.

When:

* The manager records the sale.

Expected:

* The sale is successfully recorded.
* The sale appears in the sales history.
* Inventory decreases by exactly the sold quantity.
* The operation returns a successful response/message.

Pass criteria:

* All expected results occur.
* No unrelated inventory or sales records are modified.

TC-SALE-002 – Insufficient inventory

Given:

* An authenticated POLLERIA_MANAGER.
* A valid product exists.
* Current inventory is lower than the requested sale quantity.

When:

* The manager attempts to record the sale.

Expected:

* The sale is rejected.
* Inventory remains unchanged.
* No sale record is created.
* A clear insufficient-inventory error is displayed/returned.

Pass criteria:

* No partial data modification occurs.

TC-SALE-003 – Zero quantity

Verify that a sale with quantity 0 is rejected.

Expected:

* Validation error.
* No sale created.
* Inventory unchanged.

TC-SALE-004 – Negative quantity

Verify that a sale with a negative quantity is rejected.

Expected:

* Validation error.
* No sale created.
* Inventory unchanged.

TC-SALE-005 – Missing quantity

Verify that a sale without a quantity is rejected.

Expected:

* Validation error.
* No sale created.
* Inventory unchanged.

TC-SALE-006 – Invalid quantity format

Verify that a sale containing a non-numeric or otherwise invalid quantity is rejected.

Expected:

* Validation error.
* No sale created.
* Inventory unchanged.

TC-SALE-007 – Invalid product

Verify that a sale referencing a nonexistent or invalid product is rejected.

Expected:

* Appropriate error.
* No sale created.
* Inventory unchanged.

TC-SALE-008 – Invalid date

Verify that a sale with an invalid date is rejected.

Expected:

* Validation error.
* No sale created.
* Inventory unchanged.

TC-SALE-009 – Unauthorized sale

Using an authenticated user without sales permission, attempt to create a sale.

Expected:

* Authorization error.
* No sale created.
* Inventory unchanged.

TC-SALE-010 – Unauthenticated sale

Attempt to create a sale without logging in.

Expected:

* Request is rejected or redirected according to the application's authentication behavior.
* No sale created.
* Inventory unchanged.

TC-SALE-011 – Transaction rollback

Cause a failure during the sale operation after the transaction has started, where this can be safely reproduced in the test environment.

Expected:

* Sale is not partially persisted.
* Inventory is not partially modified.
* Transaction is rolled back.

==================================================
4. USER STORY 2 – RECORD FOOD WASTE
===================================

User Story:

As a pollería manager,
I want to record food waste by product, quantity, reason, and date,
so that ChickenBuy maintains an accurate waste history and inventory.

TC-WASTE-001 – Successful waste registration

Given:

* Authenticated POLLERIA_MANAGER.
* Active product.
* Sufficient inventory.
* Positive quantity.
* Valid waste reason.
* Valid waste date.

When:

* Manager records the waste.

Expected:

* Waste record is stored.
* Waste history contains the record.
* Inventory decreases by the waste quantity.
* Success confirmation is displayed/returned.

TC-WASTE-002 – Insufficient inventory

Attempt to record waste greater than current inventory.

Expected:

* Waste record is rejected.
* Inventory remains unchanged.
* No waste record is created.
* Clear error is returned.

TC-WASTE-003 – Zero quantity

Verify that quantity 0 is rejected.

TC-WASTE-004 – Negative quantity

Verify that a negative quantity is rejected.

TC-WASTE-005 – Missing quantity

Verify that missing quantity is rejected.

TC-WASTE-006 – Invalid quantity

Verify that invalid/non-numeric quantity is rejected.

TC-WASTE-007 – Invalid product

Verify that a nonexistent or invalid product is rejected.

TC-WASTE-008 – Missing waste reason

Verify that an empty or missing waste reason is rejected.

Expected:

* Validation error.
* No waste record created.
* Inventory unchanged.

TC-WASTE-009 – Invalid date

Verify that an invalid waste date is rejected.

TC-WASTE-010 – Unauthorized waste registration

Using a user without waste-recording permission, attempt to register waste.

Expected:

* Authorization error.
* No data modified.

TC-WASTE-011 – Unauthenticated waste registration

Attempt to register waste without authentication.

Expected:

* Request rejected or redirected.
* No data modified.

TC-WASTE-012 – Transaction rollback

Verify that a failed waste transaction does not leave a partial waste record or inventory modification.

==================================================
5. USER STORY 3 – PURCHASE RECOMMENDATION
=========================================

User Story:

As a purchasing manager,
I want ChickenBuy to calculate a recommended purchase quantity using recent sales, recorded waste, and current inventory,
so that I can make more informed purchasing decisions and reduce the risk of overstock and stockouts.

BUSINESS RULES:

The recommendation uses historical consumption derived from BOTH sales and food waste.

average_daily_usage =
(sales_quantity + waste_quantity) / analysis_period_days

estimated_days_of_stock =
current_inventory / average_daily_usage

recommended_purchase_quantity =
max(
0,
(average_daily_usage × replenishment_days + safety_stock)
- current_inventory
)

Where:

* sales_quantity = total quantity sold during the configured analysis period.
* waste_quantity = total quantity wasted during the configured analysis period.
* analysis_period_days = configured analysis period.
* replenishment_days = configured replenishment/lead-time value.
* safety_stock = configured safety stock quantity.
* current_inventory = current inventory quantity.

The recommendation must never be negative.

If average_daily_usage is zero:

* The system must not produce a division-by-zero error.
* Estimated days of stock must be represented safely as unavailable/infinite according to the application's implementation.
* Recommended purchase quantity should be 0 unless the configured business rules specify a minimum stock requirement.

The recommendation formula must be applied consistently.

TC-REC-001 – Recommendation with sales and waste

Prepare a product with known:

* Sales history.
* Waste history.
* Current inventory.
* Analysis period.
* Replenishment days.
* Safety stock.

Calculate the expected result manually using the defined formula.

Request the recommendation as a PURCHASING_MANAGER.

Expected:

* Recommendation is generated.
* Both sales and waste are included.
* Returned quantity matches the expected calculation.
* Inventory is unchanged.

Pass criteria:

* Actual result equals the independently calculated expected result.

TC-REC-002 – Verify sales contribution

Create a scenario where sales contribute to consumption.

Expected:

* Increasing sales while keeping other variables constant increases average daily usage and affects the recommendation accordingly.

TC-REC-003 – Verify waste contribution

Create a scenario where waste contributes to consumption.

Expected:

* Waste is included in average daily usage.
* The recommendation reflects the additional inventory consumption caused by waste.

TC-REC-004 – Inventory sufficient

Given:

* Current inventory is greater than or equal to target stock.

Expected:

* Recommended purchase quantity is 0.

TC-REC-005 – Inventory insufficient

Given:

* Current inventory is below target stock.

Expected:

* Recommended purchase quantity is greater than 0.
* Result follows the defined formula.

TC-REC-006 – Zero consumption

Given:

* No sales during the analysis period.
* No waste during the analysis period.

Expected:

* No division-by-zero error occurs.
* Recommendation is handled safely.
* Recommended quantity is 0 unless minimum-stock configuration requires otherwise.

TC-REC-007 – Recommendation cannot be negative

Create a scenario where the formula before applying max(0, ...) produces a negative result.

Expected:

* Displayed recommendation is 0.
* Negative values are never displayed.

TC-REC-008 – Missing replenishment configuration

Request a recommendation for a product without valid replenishment configuration.

Expected:

* The system handles the condition safely.
* No incorrect recommendation is generated.
* Clear error or unavailable-result behavior is displayed.

TC-REC-009 – Recommendation does not modify inventory

Record the inventory quantity before requesting a recommendation.

Request the recommendation.

Compare inventory after the request.

Expected:

* Inventory is exactly unchanged.

TC-REC-010 – Unauthorized recommendation

Attempt to request a recommendation using a user without purchasing permission.

Expected:

* Authorization error.
* No inventory modification.

TC-REC-011 – Unauthenticated recommendation

Attempt to request a recommendation without authentication.

Expected:

* Request rejected or redirected.

TC-REC-012 – Recommendation history

If recommendation history is implemented, verify that a generated recommendation is correctly associated with:

* Product.
* Recommended quantity.
* Calculation date.
* Requesting user.
* Relevant calculation data.

==================================================
6. USER STORY 4 – INVENTORY AND STOCK RISK
==========================================

User Story:

As an inventory manager,
I want to view each product's current inventory and estimated days of stock remaining,
so that I can identify products at risk of stockout.

BUSINESS RULES:

average_daily_usage =
(sales_quantity + waste_quantity) / analysis_period_days

estimated_days_of_stock =
current_inventory / average_daily_usage

Stock status:

CRITICAL:

* Current inventory = 0.

AT_RISK:

* Estimated days of stock <= configured stockout threshold.

HEALTHY:

* Estimated days of stock > configured stockout threshold.

TC-INV-001 – Display current inventory

Login as INVENTORY_MANAGER.

Open the inventory dashboard.

Expected:

* Products are displayed.
* Current inventory is displayed for each relevant product.

TC-INV-002 – Calculate estimated days of stock

Use known inventory, sales, waste, and analysis period values.

Calculate expected days of stock manually.

Open the inventory dashboard.

Expected:

* Displayed days of stock matches the calculated value.

TC-INV-003 – Sales and waste included in consumption

Verify that both sales and waste contribute to average daily usage.

Expected:

* Days of stock reflects total consumption from both sources.

TC-INV-004 – Zero consumption

Given:

* Product has inventory.
* Product has no sales or waste during the analysis period.

Expected:

* No division-by-zero error.
* Days-of-stock value is handled safely according to the application's implementation.

TC-INV-005 – Zero inventory

Given:

* Product inventory is 0.

Expected:

* Inventory displays 0.
* Product is classified as CRITICAL.
* Negative inventory is never displayed.

TC-INV-006 – AT_RISK classification

Configure a product whose estimated days of stock is equal to or below the configured threshold.

Expected:

* Product is classified as AT_RISK.

TC-INV-007 – HEALTHY classification

Configure a product whose estimated days of stock is greater than the configured threshold.

Expected:

* Product is classified as HEALTHY.

TC-INV-008 – Unauthorized inventory access

Attempt to access the inventory dashboard using a user without inventory-view permission.

Expected:

* Authorization error or appropriate access restriction.
* No protected inventory information is exposed.

TC-INV-009 – Unauthenticated inventory access

Attempt to access inventory without authentication.

Expected:

* Request rejected or redirected.

==================================================
7. AUTHENTICATION TESTING
=========================

TC-AUTH-001 – Successful login

Verify valid credentials allow access to protected functionality.

TC-AUTH-002 – Invalid password

Verify incorrect password is rejected.

Expected:

* Authentication fails.
* Protected resources remain inaccessible.

TC-AUTH-003 – Unknown user

Verify login using an unknown email/username is rejected.

TC-AUTH-004 – Logout

Login and then logout.

Expected:

* Session is terminated.
* Protected resources are no longer accessible.

TC-AUTH-005 – Protected endpoint without authentication

Attempt to access protected endpoints without a valid session.

Expected:

* Request rejected or redirected.
* No protected information exposed.

TC-AUTH-006 – Password protection

Verify that passwords are not displayed or returned by the application.

==================================================
8. AUTHORIZATION / RBAC TESTING
===============================

Create a role-permission matrix and manually verify each relevant combination.

At minimum verify:

* POLLERIA_MANAGER → sales allowed.
* POLLERIA_MANAGER → waste allowed.
* INVENTORY_MANAGER → inventory allowed.
* PURCHASING_MANAGER → recommendations allowed.
* Unauthorized roles → requests rejected.
* Direct API requests cannot bypass RBAC.

Test both:

* UI access.
* Direct HTTP/API access.

The UI hiding a function is NOT sufficient evidence of authorization.

==================================================
9. VALIDATION TESTING
=====================

Verify:

* Missing required fields.
* Invalid product IDs.
* Nonexistent products.
* Zero quantities.
* Negative quantities.
* Non-numeric quantities.
* Invalid dates.
* Missing waste reasons.
* Invalid replenishment settings.
* Missing configuration.

For every invalid-input test verify:

1. Clear error is returned/displayed.
2. No invalid record is created.
3. Inventory is unchanged.
4. No partial transaction remains.

==================================================
10. DATABASE AND TRANSACTION TESTING
====================================

Verify atomicity of inventory-changing operations.

TC-DB-001 – Sale transaction atomicity

Verify sale persistence and inventory update succeed together.

TC-DB-002 – Waste transaction atomicity

Verify waste persistence and inventory update succeed together.

TC-DB-003 – Sale rollback

Verify a failed sale transaction leaves both sale history and inventory unchanged.

TC-DB-004 – Waste rollback

Verify a failed waste transaction leaves both waste history and inventory unchanged.

TC-DB-005 – No negative inventory

Attempt operations that could cause inventory to become negative.

Expected:

* Operation rejected.
* Inventory never becomes negative.

==================================================
11. API TESTING
===============

Manually test the main endpoints:

POST /login
POST /logout
POST /sales
POST /waste
GET /inventory
GET /recommendations/<product_id>

For each endpoint verify:

* Authentication behavior.
* Authorization behavior.
* Valid input.
* Invalid input.
* HTTP status code.
* Response structure.
* Error behavior.
* Data modification behavior.

Verify that sensitive information is never returned.

==================================================
12. UI TESTING
==============

Verify:

* Login page works.
* Role-appropriate navigation is displayed.
* Sales page works for authorized users.
* Waste page works for authorized users.
* Inventory dashboard displays inventory.
* Stock risk is clearly visible.
* Estimated days of stock is understandable.
* Purchase recommendations are clearly displayed.
* Validation errors are understandable.
* Successful operations provide confirmation.
* Unauthorized functionality is not exposed through navigation.
* UI remains usable with validation errors.

==================================================
13. EDGE CASES
==============

Include manual tests for:

* Inventory exactly equal to sale quantity.
* Inventory exactly equal to waste quantity.
* Sale quantity of 0.
* Waste quantity of 0.
* Very small positive quantities.
* Very large quantities.
* Zero inventory.
* Zero consumption.
* No historical data.
* Only sales history.
* Only waste history.
* Both sales and waste history.
* Inventory exactly at the stockout threshold.
* Inventory just above the stockout threshold.
* Inventory just below the stockout threshold.
* Recommendation exactly 0.
* Recommendation exactly equal to 1.
* Recommendation that would otherwise be negative.
* Missing replenishment configuration.
* Inactive or invalid products if supported by the implementation.

==================================================
14. TEST DATA
=============

Use the application's seed data where possible.

Document the test data required for each test.

When a calculation test requires specific values, explicitly state:

* Product.
* Initial inventory.
* Sales quantity.
* Waste quantity.
* Analysis period.
* Replenishment days.
* Safety stock.
* Stockout threshold.
* Expected average daily usage.
* Expected days of stock.
* Expected purchase recommendation.

The tester must be able to independently reproduce the expected calculation.

==================================================
15. TEST CASE FORMAT
====================

Every test case must use this format:

* [ ] Test Case ID: Unique ID

  * Title: Short descriptive title
  * User Story: Related user story or functional area
  * Priority: High / Medium / Low
  * Preconditions: Required setup
  * Test Data: Specific values required
  * Steps:

    1. Step-by-step action.
    2. Step-by-step action.
    3. Step-by-step action.
  * Expected Result: What the tester should observe
  * Pass Criteria: Exact condition for passing
  * Actual Result: To be completed by tester
  * Status: PASS / FAIL / BLOCKED
  * Notes/Evidence: Optional screenshot or observation reference

==================================================
16. TEST COVERAGE REQUIREMENTS
==============================

The final manual test plan must cover:

* All four user stories.
* Every acceptance criterion.
* Authentication.
* Authorization/RBAC.
* UI behavior.
* API behavior.
* Input validation.
* Error handling.
* Inventory consistency.
* Transaction rollback.
* Inventory non-negative constraint.
* Average consumption calculation.
* Days-of-stock calculation.
* Stockout classification.
* Purchase recommendation calculation.
* Sales contribution to consumption.
* Waste contribution to consumption.
* Zero-consumption behavior.
* Zero inventory behavior.
* Boundary conditions.
* Missing configuration.
* Recommendation history where implemented.

Do not omit negative tests.

Do not test only the happy path.

==================================================
17. TRACEABILITY
================

Include a final requirements traceability matrix.

Map:

User Story / Requirement → Test Case IDs → Coverage Status

At minimum:

US1 → TC-SALE-xxx
US2 → TC-WASTE-xxx
US3 → TC-REC-xxx
US4 → TC-INV-xxx

Also map:

Authentication → TC-AUTH-xxx
Authorization → RBAC test cases
Validation → Validation test cases
Transactions → TC-DB-xxx
API → API test cases
UI → UI test cases

Every acceptance criterion must have at least one corresponding manual test case.

==================================================
18. TEST EXECUTION SUMMARY
==========================

Include a final execution summary containing:

* Total test cases.
* Passed.
* Failed.
* Blocked.
* Not executed.
* Defects discovered.
* Critical defects.
* Major defects.
* Minor defects.
* Overall MVP readiness assessment.

The summary should be designed so a human tester can fill it in after execution.

==================================================
19. IMPORTANT TESTING RULES
===========================

STRICTLY DO NOT:

* Generate application code.
* Generate Python code.
* Generate pytest code.
* Generate automation scripts.
* Modify the application.
* Invent features not present in the specification or implementation.
* Assume a test passes without execution.
* Replace manual test steps with implementation details.

The output must be a MANUAL TEST PLAN for human testers.

Use concrete, executable steps rather than vague statements such as:

* "Verify that it works."
* "Check the calculation."
* "Test authorization."

Instead, provide specific actions and observable expected results.

Use the actual implementation provided with this prompt to resolve details such as:

* Exact page names.
* Exact navigation.
* Exact form fields.
* Actual response behavior.
* Actual HTTP status codes.
* Actual validation messages where observable.

If the implementation differs from the specification, explicitly identify the discrepancy in a section called:

## IMPLEMENTATION VS SPECIFICATION DISCREPANCIES

Do not silently assume that either one is correct.

==================================================
20. FINAL OUTPUT
================

Return the complete manual test plan in Markdown.

Organize it into:

1. Test Plan Overview
2. Test Environment
3. Test Data
4. Authentication Tests
5. Authorization/RBAC Tests
6. User Story 1 – Sales Tests
7. User Story 2 – Waste Tests
8. User Story 3 – Purchase Recommendation Tests
9. User Story 4 – Inventory and Stock Risk Tests
10. Validation Tests
11. Error Handling Tests
12. Database and Transaction Tests
13. API Tests
14. UI Tests
15. Edge and Boundary Tests
16. Requirements Traceability Matrix
17. Implementation vs Specification Discrepancies
18. Test Execution Summary
19. Defect Log Template

The test plan must be comprehensive enough that another student or evaluator can execute the tests without needing to interpret the original user stories.

Do not provide explanations outside the test plan.

```

## Transition Phase

### Deployment Platform

PythonAnywhere

