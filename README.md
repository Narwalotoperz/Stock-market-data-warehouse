# Introduction
The main objective of the project is to design and implement an infrastructure that enables the automatic retrieval, processing, and archiving of financial data from public sources in a relational database. The collected data includes both detailed financial statements of publicly listed companies (balance sheet, income statement, cash flow), as well as market data, macroeconomic indicators, and metadata related to stock indices and countries. The system is designed to be extended in the future with capabilities for calculating financial ratios and performing statistical and predictive analyses.

# Tools Used
The following tools and technologies were used in the project:
- **Python** – the main programming language used for data extraction, transformation, and communication with the database.
- **yfinance** – a library for retrieving financial data on companies and indices from Yahoo Finance.
- **wbdata** – a library for downloading macroeconomic data from the World Bank.
- **pandas** – a tool for structured data manipulation in Python.
- **SQLAlchemy** – an ORM library enabling integration with the database.
- **Snowflake** – a relational database used for storing data.
- **Jupyter Notebook** – a runtime environment for code exploration and testing.
- **Amphi** – a tool for building simple ETL pipelines with graphical representation of Python code.
- **Power BI Desktop** – software for building interactive dashboards and analyses.

# Part One – Data Acquisition
The first phase of the project focused on obtaining the data required for subsequent steps. Key tasks included retrieving data from various sources and integrating them. These sources included World Bank Open Data and Yahoo Finance. Exploratory data analysis was also conducted to understand the dataset, determine quality, identify useful subsets, and detect potential implementation obstacles.

Basic filtering and cleaning were performed on the data before saving it to a temporary SQLite database. Core transformations were deferred to the ETL stage to improve monitoring and quality control and enhance pipeline resilience.

# Part Two – Analysis and Segmentation
The goal of this phase was to verify the data’s analytical usefulness before moving into full-scale reporting and visualization.

Key activities included:
- Creating a logical data warehouse model,
- Analysing the structure and content of each table,
- Conducting initial financial analysis on the prepared model.

## Initial Data Exploration with Python
A small dataset of several publicly listed companies was downloaded to analyze structure, types, metrics, missing data, and naming conventions. A Python script inspected missing values, numeric formats, date formats, and financial indicator labels. This helped identify key analytical variables (e.g., Open, Close, Volume, Revenue, NetIncome).

## Initial Financial Analysis – Selecting Required Metrics
The aim was to select appropriate subsets of data for further work and ensure each column had analytical relevance in technical, fundamental, or macroeconomic analysis. This phase refined the initial warehouse structure and supported preliminary validation against external sources.

# Data Warehouse Structure – Dimensions and Facts
Data was segmented using dimensional modeling.  
- **Fact tables**: numeric, aggregatable data (e.g., prices, volumes, revenues).  
- **Dimension tables**: descriptive data (e.g., companies, dates, industries, countries).

A schema visualization helped define data flows and analytical use cases.

## Building the Test Database
A larger dataset (≈1000 companies, one-year scope) was collected. Data extraction was time-consuming (20–30 minutes per table). After cleaning, data was loaded into SQLite via SQLAlchemy. Raw CSVs totaled 56 MB, but the structured SQLite database required only 41 MB due to indexing and optimization.

# Analysis with Power BI
Data was imported into Power BI to build the first reports. The goal was to verify:
- completeness and correctness,
- the usefulness of metrics,
- errors or gaps,
- feasibility of planned reports.

### Connecting Power BI to SQLite via ODBC
An ODBC driver and DSN were configured. Power BI detected relationships automatically, but many were incorrect and required manual adjustment based on primary/foreign keys and filter direction.

# Designing Technical Analysis Dashboard in Power BI
The dashboard included technical indicators such as MACD, EMA, and Signal Line.

## Experiments with DAX
Attempts to compute indicators directly in DAX caused performance issues, especially in DirectQuery mode. Even simplified SMA-based calculations were inefficient for large datasets.

## Moving Calculations to Power Query
Calculations were moved to Power Query with:
- grouping by ticker,
- indexing per group,
- iterative computations.

Performance issues remained due to ODBC and local hardware limitations.

### Conclusion
Indicator calculations should be moved to ETL or cloud computing (e.g., Snowflake) to improve:
- performance,
- dashboard responsiveness,
- scalability.

Final dashboards used Power Query with precomputed indicator columns.

# Data Structure and Description

## Company Data (via yfinance)
- **Balance Sheet** – assets, liabilities, equity  
- **Cash Flow** – operational, investment, financing flows  
- **Income Statement** – revenues, costs, profits  
- **Market Facts** – Open, High, Low, Close, Volume  
- **Ticker metadata** – sector, country, market cap, P/E ratio  

Key fields: **Ticker**, **Date**.  
Transformations included cleaning, transposing, and standardizing units and formats.

## Macroeconomic Data (via wbdata)
Includes yearly:
- GDP,
- inflation,
- unemployment,
- public debt,
- exports,
- investments,
- population.

## Time Dimension
Dim_Dates: date, year, quarter, month, weekday, weekend, public holidays (Poland).

## Corporate Events
Events_Facts: dividends, splits; linked to tickers and dates.  
Optional Events_Dim: event types.

## Dimension Tables
- Tickers_Dim  
- Index_Dim  
- Country_Dim  
- Dates_Dim  
- Events_Dim  

## Fact Tables
- Ticker_Market_Facts  
- Index_Facts  
- Balance_Sheet  
- Income_Statement  
- Cash_Flow  
- Macroeconomics_Facts  
- Events_Facts  
- Financial_Metrics_Facts  
- Financial_Info  

# Part Three – ETL
ETL used CSV data as input. Transformations were performed in **Amphi**, and data was loaded into **Snowflake**.

## Preparing the Warehouse in Snowflake
This included:
- creating the warehouse and compute resources,  
- configuring users and roles,  
- creating tables with keys and data types.  

All operations were performed using Snowflake Notebooks (SQL + Python).

## Data Transformation with Amphi
Transformations included:
- removing low-quality or redundant columns,  
- computing metrics,  
- merging tables via foreign keys,  
- removing duplicates,  
- standardizing formats.

More complex logic was implemented via Python modules inside Amphi.

## Loading Data into Snowflake
Snowflake integration modules handled the import.  
Final warehouse size: **375 MB**, with most data in **TICKER_FACT**.  
Snowflake compression allowed ~4 million rows to fit into ~290 MB.

# Part Four – Data Analysis and Visualization

## Dashboard Development in Power BI
Power BI connected to Snowflake. Work began in **DirectQuery**, but **Import mode** was chosen for better performance and flexibility.

The PBIX model size was **740 MB**, still performing efficiently.  
Performance Analyzer showed:
- slowest visuals: ~531 ms,
- after interactions: ~522–524 ms,
- over 70 events tested, none >600 ms.

This confirmed good optimization.

# Summary
The project demonstrated that modern cloud, programming, and analytical tools can be integrated to build an advanced financial data analytics system. The solution proved to be functional, cost-efficient, flexible, and highly scalable, with strong potential for further development.





# Wprowadzenie
Głównym założeniem projektu jest zaprojektowanie i wdrożenie infrastruktury, która umożliwi automatyczne pobieranie, przetwarzanie oraz archiwizowanie danych finansowych z publicznych źródeł w relacyjnej bazie danych. Zgromadzone dane zawierają zarówno szczegółowe dane sprawozdawcze spółek notowanych na giełdzie (bilans, rachunek zysków i strat, przepływy pieniężne), jak również dane rynkowe, makroekonomiczne oraz metadane indeksów giełdowych i krajów. System przewiduje późniejszy rozwój o możliwość kalkulacji wskaźników finansowych oraz prowadzenia analiz statystycznych i predykcyjnych.

Użyte narzędzia
Do realizacji projektu wykorzystano następujące narzędzia i technologie:
•	Python – główny język programowania, wykorzystany do ekstrakcji danych, transformacji i komunikacji z bazą danych.
•	yfinance – biblioteka do pobierania danych finansowych spółek i indeksów z Yahoo Finance.
•	wbdata – biblioteka do pobierania danych makroekonomicznych z Banku Światowego.
•	pandas – narzędzie do strukturalnej manipulacji danymi w Pythonie.
•	SQLAlchemy – biblioteka ORM umożliwiająca integrację z bazą danych.
•	Snowflake – relacyjna baza danych wykorzystywana do przechowywania danych.
•	Jupyter Notebook – środowisko uruchomieniowe do eksploracji i testowania kodu.
•	Amphi - narzędzie do wykonywania prostych pipelinów ETL które w formie graficzne przedstawia kod Python
•	Power Bi Desktop - program do budowania interaktywnych dashboardów i analiz.

 
## Pierwsza część projektu – pozyskiwanie danych
Pierwsza faza projektu koncentruje się na pozyskaniu danych niezbędnych do dalszych działań. Na tym etapie prac kluczowe było pobranie danych z różnych punktów, a następnie zintegrowanie ich. Do wspomnianych źródeł zaliczało się World Bank Open Data oraz Yahoo Finance. Przeprowadzono również szereg badań z zakresu eksploracji danych. Celem tych działań było poznanie zbioru, decyzje odnoszące się do wyboru odpowiednich podzbiorów do dalszych prac, określenie jakości i przydatności danych oraz wykrycie potencjalnych przeszkód w dalszej implementacji.
Na danych, które następnie miały trafić do dalszej obróbki w kolejnych etapach przeprowadzono bardzo pobieżny proces filtrowania i porządkowania danych. Głównym celem było umożliwienie podstawowej walidacji danych oraz zapis ich do tymczasowej bazy danych SQLite. Właściwa część transformacyjna została przypisana do etapu implementacji procesu ETL. Takie podejście miało na celu lepszy monitoring i kontrole jakości danych, a także zwiększa odporność całego pipelinu na awarie i błędy.  

 
## Druga część projektu – analiza i segmentacja
W tej fazie celem było sprawdzenie przydatności danych pod kontem analitycznym. Ważne było uniknięcie sytuacji, w której dopiero na ostatnim etapie w czasie analizy i wizualizacji okazuje się, że dane nie nadają się do celu, do którego pierwotnie je przygotowywano. Było to działanie kluczowe do określenia dalszego kursu prac. Działania podjęte w tej fazie to przede wszystkim wykonanie logicznego planu hurtowni danych na bazie pozyskanych danych a następnie przeanalizowanie struktury i zawartości każdej tabeli. Później na tak wstępnie przygotowanym modelu wykonano przykładową analizę finansową.
Wstępna eksploracja danych z wykorzystaniem Pythona
Rozpoczęto od pobrania i eksploracji danych dotyczących odnoszących się do finansów kilku spółek notowanych na giełdzie, w krótkim przedziale czasowym. Mimo skromnego zakresu informacje pozwoliły na zbadanie struktury danych, typów, metryk i potencjalnych problemów z ich wykorzystaniem.
Przygotowany skrypt w Pythonie, który został wykorzystany do przeglądu danych sprawdzał, czy występują braki, analizował formaty liczbowe i daty, a także pomagał w lepszym zrozumieniu nazw wskaźników finansowych. To pozwoliło wskazać, które zmienne będą kluczowe (Open, Close, Volume, Revenue czy NetIncome) i będą miały znaczenie w dalszej analizie, a które można bezpiecznie odrzucić. Dużej uwagi wymagało też zrozumienie nazw kolumn. Wiele z nich miało skrótowe, specjalistyczne oznaczenia, które wymagały weryfikacji w dokumentacji.
Wstępna analiza finansowa – dobieranie potrzebnych metryk
Celem tego etapu było wybranie odpowiednich podzbiorów danych do dalszego etapu prac. Każda pobrana kolumna powinna mieć przypisane przeznaczenie pod kontem użyteczności w analizie technicznej, fundamentalnej lub makroekonomicznej. Analiza dotyczyła wybranej spółki i miała również ocena możliwości pobranych danych pod kontem dostępnych metryk. Dzięki tej fazie udało się doprecyzować wstępnie ustaloną strukturę hurtowni danych. Dodatkowo można było przeprowadzić wstępną ocenę poprawności danych oraz obliczanych wskaźników względem innych źródeł oraz akceptowalnych norm rynkowych.
 
### Projektowanie struktury hurtowni – model wymiarów i faktów
Posiłkując się wiedzą zdobytą podczas fazy początkowej eksploracji oraz analizy przystąpiono do segmentacji danych w myśl zasad modelowania wymiarowego. Dane, typowo dla budowy hurtowni tego typu, zostały podzielone na tabele wymiarów i faktów. Umożliwiło to łatwiejsze zarządzanie i późniejszą analizę za pomocą narzędzi takich jak Power BI Desctop.
W tabelach faktów umieszczono informacje liczbowe, mierzalne, które podlegają agregacji (np. ceny akcji, wolumeny, przychody, zyski). Tabele wymiarów zawierały z kolei opisy i konteksty, np. dane o spółkach (Tickers), daty (Dim_Dates), geolokalizację, branże lub typy zdarzeń korporacyjnych. Taka struktura została zwizualizowana w postaci schematu, co pozwoliło wyobrazić sobie przepływ zapytań i raportów w hurtowni danych.
Umożliwiło to określenie, w jaki sposób dane będą wykorzystywane analitycznie, jakie zapytania będą realizowane, a także które elementy mogą wymagać dodatkowego uzupełnienia.
Budowa testowej bazy danych 
Po zaprojektowaniu struktury hurtowni przystąpiono do kolejnej fazy projektu jakim było pobranie większego wolumenu danych i zbudowanie testowej bazy danych z zastosowaniem przygotowanego wcześniej modelu. Rzeczony zbiór danych obejmował niemal 1000 spółek notowanych na giełdzie z okresu roku oraz pozostałe dane finansowe mające charakter fundamentalny.
Proces pobierania danych okazał się czasochłonny. Sam przebieg skryptu Pythona dla każdej tabeli trwał około 20-30 minut. Już na tym etapie liczono się więc z tym, że pobieranie danych dla docelowej hurtowni, obejmującej dane z znaczenie szerszego zakresu czasowego, będzie kwestią kilki lub kilkunastu godzin. Pozyskanie tej wiedzy było kolejnym argumentem uzasadniającym wykonanie fazy testowej na mniejszym wolumenie danych, bez niego byłoby trudno ocenić wymagania techniczne ostatecznej iteracji.
W kolejnym kroku, po oczyszczeniu, dane zostały przesłane do bazy SQLite za pomocą biblioteki SQLAlchemy. Proces został wykonany zgodnie z wcześniej zaprojektowanym modelem danych, Baza miała spełniać funkcje prototypu z jednoczesnym umożliwianiem szybkiego i prostego przeglądania danych bez konieczności operowania na plikach tekstowych. Co ciekawe, pomimo, że surowe dane w formacie CSV zajmowały łącznie 56 MB, baza danych po ich zaimportowaniu i indeksowaniu miała rozmiar zaledwie 41 MB. Ukazuje to, jak istotną rolę w efektywności przechowywania danych odgrywa ich strukturalizacja i optymalizacja.
 
### Analiza za pomocą wizualizacji w Power BI
Na zakończenie tej fazy baza danych została zaimportowana do Power BI, gdzie przygotowano pierwsze raporty i dashboardy. Celem było:
•	sprawdzenie czy dane są kompletne i poprawnie połączone,
•	wytypowanie najbardziej użytecznych metryk (np. do wykresów kursów akcji, wolumenów, przychodów),
•	wykrycie ewentualnych błędów i braków,
•	zweryfikowanie, czy wszystkie założone raporty będą możliwe do przygotowania z wykorzystaniem tak zorganizowanej hurtowni.
Analiza ta umożliwiła wskazanie obszarów, które wymagają udoskonalenia, np. uzupełnienia danych o kolejne wskaźniki, korekty formatów dat czy przeliczenia niektórych wartości. Określono także, które dane są zbędne i mogą być pominięte w finalnej wersji hurtowni, co wpłynie na wydajność i czytelność systemu.
Aby móc połączyć się z lokalną bazą danych SQLite z poziomu Power BI i przeprowadzić wstępną analizę przekrojową oraz wizualizację danych, konieczne było zainstalowanie odpowiedniego sterownika ODBC (ang. Open Database Connectivity) dla SQLite i skonfigurowanie nowego źródła danych.
ODBC to otwarty standard opracowany przez firmę Microsoft, umożliwiający aplikacjom (takim jak Power BI, Excel, Tableau czy inne narzędzia analityczne) komunikację z różnymi systemami zarządzania bazami danych (DBMS) za pośrednictwem wspólnego interfejsu. Główną zaletą ODBC jest jego niezależność od konkretnego systemu bazodanowego – aplikacja korzysta z tego samego mechanizmu połączenia, niezależnie od tego, czy źródłem danych jest SQL Server, PostgreSQL, MySQL, czy właśnie SQLite.
Po zainstalowaniu ODBC dla SQLite, możliwe było stworzenie tzw. DSN (Data Source Name) – czyli zdefiniowanego punktu połączenia, w którym wskazuje się ścieżkę do pliku bazy danych .sqlite oraz inne niezbędne parametry (np. tryb odczytu, uprawnienia). Dzięki temu Power BI mógł nawiązać połączenie z bazą, odczytać dostępne tabele i umożliwić dalszą pracę nad raportami oraz eksplorację danych. ODBC działa jako warstwa pośrednia, tłumacząca zapytania wysyłane z poziomu Power BI na język zrozumiały dla danego silnika bazy danych – w tym przypadku SQLite – a następnie zwracająca wyniki w ujednoliconej formie.
Podczas importu danych z bazy SQLite do Power BI, system automatycznie wykrył i utworzył relacje pomiędzy tabelami. Niestety, wykryte relacje były:
•	niepoprawne logicznie – nie odzwierciedlały rzeczywistej struktury danych,
•	w niektórych przypadkach oparte na nieistniejących lub nieunikalnych kolumnach,
•	lub w ogóle nie tworzyły się tam, gdzie powinny.
W efekcie raport działał niepoprawnie lub nie zwracał danych zgodnie z oczekiwaniami.
Błędne relacje wygenerowane automatycznie przez Power BI musiały zostać poprawione ręcznie. Nowe relacje zostały wykonane:
•	zgodnie z kluczami głównymi i obcymi między tabelami (np. TickerId, Date, itp.),
•	z odpowiednim kierunkiem filtrowania (jednokierunkowe vs dwukierunkowe),
•	ustalając unikalność po stronie klucza głównego.
Projektowanie dashboardu analizy technicznej w Power BI
W ramach projektu, kluczowym etapem było zaprojektowanie dashboardu Power BI wspierającego analizę techniczną danych giełdowych, z naciskiem na implementację popularnych wskaźników takich jak MACD, EMA i Signal Line. Z racji charakteru danych (czasowych, wysokoczęstotliwościowych i licznych), proces ten wiązał się z istotnymi wyzwaniami zarówno obliczeniowymi, jak i projektowymi.
Eksperymenty z DAX – ograniczenia modelu
Pierwszym podejściem było zastosowanie języka DAX (Data Analysis Expressions) w celu obliczania wskaźników technicznych bezpośrednio w modelu danych. Analizowano m.in. możliwość budowy średnich kroczących (SMA/EMA) z wykorzystaniem funkcji takich jak VAR, FILTER, TOPN, AVERAGEX.
Wnioski z tego etapu były jednak mało optymistyczne:
•	Nawet stosunkowo proste miary, takie jak AVERAGEX(TOPN(...)), okazywały się zbyt kosztowne obliczeniowo w modelu opartym na DirectQuery/ODBC (połączenie z bazą SQLite).
•	Power BI próbował dynamicznie przeliczać miary dla każdego punktu danych, co prowadziło do błędów wydajnościowych i spadku responsywności raportu.
•	Próba uproszczenia – SMA dla MACD
W kolejnym kroku, w celu optymalizacji, zdecydowano się na uproszczone podejście polegające na obliczaniu średniej z 9 ostatnich wartości MACD (czyli SMA zamiast EMA). Choć rozwiązanie to pozwoliło przyspieszyć działanie na mniejszych zestawach danych, to w przypadku przetwarzania informacji o setkach tickerów i długim zakresie czasowym nadal generowało znaczne obciążenie systemu i nie nadawało się do pracy produkcyjnej.
Przeniesienie obliczeń do Power Query
Ostatecznie podjęto decyzję o przeniesieniu obliczeń wskaźników technicznych do warstwy Power Query.
W celu poprawności obliczeń zastosowano m.in.:
•	Grupowanie danych po tickerze,
•	Tworzenie indeksów w ramach każdej grupy,
•	Iteracyjne przeliczanie wartości wskaźników (mimo ograniczeń interfejsu Power Query).
Problemy wydajnościowe
Ten etap ujawnił kolejne ograniczenia – tym razem sprzętowe i wydajnościowe:
•	Połączenie Power BI z bazą SQLite przez ODBC okazało się powolne i niestabilne.
•	Przeliczanie danych w Power Query na lokalnym sprzęcie (laptopie) wiązało się z długim czasem ładowania, nagrzewaniem komputera i obniżoną produktywnością.
•	Przy większych zbiorach danych dynamiczne transformacje przestawały być możliwe do efektywnej realizacji w lokalnym środowisku.
Wnioski
W oparciu o powyżej opisane doświadczenia, podjęto decyzje się przeniesienie logiki obliczeniowej do warstwy ETL lub obliczeń w chmurze, np. z wykorzystaniem Snowflake, co pozwoli:
•	Odciążyć lokalny sprzęt,
•	Zapewnić wydajność przetwarzania i szybkość działania dashboardu,
•	Utrzymać wysoką responsywność interfejsu użytkownika w Power BI lub innym narzędziu do tworzenia dashboardów np. Snowflake,
•	Elastycznie skalować system dla wielu tickerów i dłuższych okresów danych.
Ostateczna struktura dashboardu została oparta o przekształcone dane w Power Query, zawierające gotowe do wizualizacji kolumny z wartościami wskaźników. Dzięki temu możliwe było szybkie budowanie wykresów liniowych, słupkowych i analitycznych z interpretacją sygnałów transakcyjnych oraz wizualną analizą trendów.
Struktura i opis danych
Dane spółek giełdowych
System wykorzystuje bibliotekę yfinance do pozyskiwania danych fundamentalnych oraz rynkowych na poziomie spółki:
•	Balance Sheet (balance_sheet, quarterly_balance_sheet) – dane dotyczące aktywów, pasywów i kapitałów własnych.
•	Cash Flow (cashflow, quarterly_cashflow) – dane o przepływach pieniężnych z działalności operacyjnej, inwestycyjnej i finansowej.
•	Income Statement (financials, quarterly_financials) – dane o przychodach, kosztach, zyskach i podatkach.
•	Market Facts (.history()) – dane o notowaniach dziennych (Open, High, Low, Close, Volume).
•	Tickers Dim (ticker.info) – metadane: sektor, kraj, kapitalizacja rynkowa, wskaźnik P/E.
Dane historyczne są zorganizowane wokół kluczy: Ticker (symbol spółki) oraz Date (rok/kwartał). Część danych wymagała przetransponowania, oczyszczenia z wartości pustych oraz ujednolicenia jednostek i formatów dat.
Dane makroekonomiczne
Dane pochodzą z API Banku Światowego, pobierane za pomocą wbdata. Obejmują one podstawowe wskaźniki makroekonomiczne w ujęciu rocznym:
•	PKB, 
•	inflacja, 
•	bezrobocie,
•	dług publiczny, 
•	eksport, 
•	inwestycje,
•	populacja.
Dane przypisane są do konkretnego kraju i roku. Struktura tabeli Country_Facts pozwala na dalsze łączenie z analizami rynków kapitałowych w ujęciu regionalnym.
Wymiar czasu
Tabela Dim_Dates stanowi wymiar kalendarzowy, generowany automatycznie, zawiera informacje o dacie, roku, kwartale, miesiącu, dniu tygodnia, weekendzie oraz dniu ustawowo wolnym (dla Polski). Tabela ta pełni rolę pomocniczą w analizach czasowych.
Zdarzenia finansowe
Tabela Events_Facts gromadzi dane o wydarzeniach korporacyjnych takich jak wypłaty dywidend i splity akcji. Każde zdarzenie jest przypisane do konkretnego tickera i daty. Opcjonalnie może być wspierane przez tabelę Events_Dim, zawierającą typy zdarzeń.
Tabele wymiarów
•	Tickers_Dim – opis spółek,
•	Index_Dim – lista indeksów giełdowych,
•	Country_Dim – nazwy i identyfikatory krajów,
•	Dates_Dim – oś czasu
•	Events_Dim – typy zdarzeń korporacyjnych

Tabele faktów
•	Ticker_Market_Facts – dzienne notowania spółek,
•	Index_Facts – dzienne notowania indeksów,
•	Balance_Sheet, Income_Statement, Cash_Flow – dane fundamentalne,
•	Mactoeconomics_Facts – makroekonomia,
•	Events_Facts – zdarzenia korporacyjne,
•	Finantial_Metrics_Facts – wartości obliczonych wskaźników finansowych.
•	Finantial_Info – informacje o firmie (zmienne w czasie)

 
## Trzecia część projektu – ETL
ETL został zrealizowany w formie ekstrakcji z danych z przygotowanych wcześniej plików CSV. Następnie potrzebne transformacje zostały zrealizowane za pomocą narzędzia Amphi  czyli opensoucowej platformy umożliwiającej transformacje danych z kontrola błędów oraz przesyłanie ich do Snowfkale. Uprzednio w Snowflake został przygotowany szczegłółowy schemat hurtowni.
Przygotowanie schematu hurtowni w Snowflake
Przed przystąpieniem do importu danych do bazy należy najpierw tę bazę przygotować. Głównym aspektem jest przygotowanie schematu bazy, czyli wszystkich tabel wraz z kluczami głównymi, kluczami obcymi, typami danych, użytkowników wraz z uprawnieniami do modyfikacji tabel (w tym importu danych). Wszystko to można przygotować za pomocą Notebook’a w Snowflake. Jest to narzędzie dostosowane zarówno do pisania w SQL jak i w Pythonie. Możliwe jest z tej pozycji zawiadywać wszystkimi funkcjami dostępnymi z poziomu interfejsu graficznego oraz więcej.
Pierwszym krokiem było stworzenie hurtowni danych wraz z zasobami obliczeniowymi. 

Następnie należy uaktywnić odpowiednich użytkowników oraz hurtownie i stworzyć schemat tabel.

### Transformacja danych
Na tym etapie wykorzystane zostało narzędzie Amphi.  Amphi to lekkie narzędzie do eksploracji i przetwarzania danych w Jupyter Lab, stworzone z myślą o użytkownikach pracujących z danymi tabelarycznymi (np. pandas.DataFrame). Umożliwia szybki podgląd, filtrowanie, sortowanie i podstawową analizę danych w trybie interaktywnym, bez konieczności pisania dodatkowego kodu.
Zainstalować narzędzie można za pomocą systemu zarządzania środowiskiem programistycznym conda. Wystarczy w Anaconda Console wpisać conda install -c conda-forge Amphi po instalacji w środowisku, w którym zostało zainstalowane Amphi po uruchomieniu jupyter lab mamy możliwość tworzenia przepływów danych.
W fazie transformacji zostały podjęte działania mające na celu ustrukturyzowanie oraz podniesienie jakości danych. Zostały wykonane między innymi operacje:
•	Usunięcia kolumn z dużymi brakami danych lub z niską przydatnością dla końcowej analizy.
•	Obliczenia nowych metryk.
•	Scalanie danych na podstawie klucze obce w celu utworzenia spójnych struktur analitycznych (np. łączenie tabel faktów z wymiarami).
•	Identyfikacja i usunięcie duplikatów.
•	Ujednolicenie formatów danych (np. daty, wartości liczbowych, tekstów).
W Apmhy bardziej skomplikowane transformacje należy przeprowadzać za pomocą kodu w Python. Wybieramy specjalny moduł, wewnątrz którego wpisujemy kod. Pod zmienną input przypisujemy wejście z poprzedniego modułu a pod zmienną output wyjście do kolejnego modułu.

## Załadunek danych do Snowflake
Ostatnim elementem przepływu jest import danych do bazy w Snowflake. Można to zrobić poprzez moduł integracyjny dedykowany Snowflake. Należy jedynie dodać do niego dane konta oraz wcześnie stworzonego w tym celu użytkownika i roli.

Po zaimportowaniu do Snowflake dane prezentują się następująco:

Jak widać w powyższej tabeli wolumen przechowywanych danych nie jest bardzo duży. Hurtownia zawiera zaledwie 375 MB pamięci z czego znaczącą większość stanowi główna tabela faktów, czyli TICKER_FACT.  Snowflake znakomicie kompresuje dane, a dodatkowo tabele zawierają głównie dane liczbowe więc typ zajmujący bardzo mało miejsca. W rezultacie w skromnych 290MB można było zmieścić 4 miliony wierszy.

## Czwarta część projektu – przygotowanie analizy danych wraz z wizualizacją

Proces tworzenia dashboardów w Power BI
W celu przeprowadzenia analizy zebranych danych zbudowano dashboard za pomocą narzędzia Power BI.  Tworzenie dashboardu rozpoczęło się od integracji z bazą danych Snowflake, skąd zostały zaciągnięte surowe dane. Początkowo dane były ładowane w trybie Direct Query, co pozwalało na bezpośrednią pracę na źródle i szybką weryfikację struktury danych. Ze względu na wydajność oraz możliwość dalszego przetwarzania, zdecydowano się jednak na przejście na tryb importu danych (kopii danych) do Power BI, co umożliwiło bardziej elastyczne modelowanie i skróciło czas odświeżania raportu. Proces integracji źródła danych przebiegał bardzo podobnie jak to było w przypadku Amphi. Należało wprowadzić dane konta wraz z stworzonym wcześniej do podobnych celów użytkownikiem i hasłem, który ma dostęp do docelowej hurtowni.

Ze względu na to że zbiór danych na bazie, którego stworzono dashboard nie był bardzo duży pod kątem objętości model PBIX miał 740MB. Przy tej wielkości pliku Power BI działa on szybko, natomiast wszelka praca związana z obliczaniem metryk wewnątrz modelu była bardzo żmudna i długa. Liczenie metryk dla tabeli TICKER_FACTS potrafiło zająć kilkadziesiąt minut ponieważ model łączył się wtedy z bazą i aktualizował dane. Po zapisaniu danych lokalnie pomimo zwiększenia ilości wymaganej pamięci RAM i wielkość pliku .pbix, model działał szybciej. Płynność korzystania z dashboardu to powód dla którego zdecydowano się w tym przypadku zamiast korzystania z opcji Direct Query skopiować dane do pliku. Wewnątrz Power BI Desktop jest wbudowane narzędzie o nazwie Analizator Wydajności. Można z jego pomocą sprawdzić czas wykonywania poszczególnych akcji w naszym modelu. Przeprowadzono kilka testów z wykorzystaniem analizatora i zmierzono czasy ładowania wizualizacji zarówno podczas pierwszego uruchomienia, jak i po zmianie filtrów (fragmentatorów). Najwolniejsze wizualizacje ładowały się początkowo w ok. 531 ms (np. „Marża Zysku Brutto”, „Marża EBITDA”), co jest bardzo dobrym wynikiem. Po interakcji z fragmentatorami czas odpowiedzi pozostał na podobnym poziomie – ok. 522–524 ms, co świadczy o stabilnej wydajności modelu. Łącznie przeanalizowano ponad 70 zdarzeń ładowania, z których żadna nie przekroczyła 600 ms. Wskazuje to, że model jest dobrze zoptymalizowany pod względem DAX, struktury danych i rozmiaru tabel.

Podsumowując, praca udowodniła, że zintegrowane wykorzystanie nowoczesnych narzędzi chmurowych, programistycznych i analitycznych pozwala na samodzielne zbudowanie zaawansowanego systemu do analizy danych finansowych. Wyniki projektu potwierdzają, że możliwe jest stworzenie rozwiązania nie tylko funkcjonalnego, ale również efektywnego kosztowo, otwartego i elastycznego i z dużym potencjałem dalszego rozwoju.
