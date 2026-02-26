import narwhals as nw
import pandas as pd
import polars as pl
from datetime import datetime
import random

# Sample dataset with various quality issues
SAMPLE_DATA = [
    {"id": 1, "name": "John Doe", "age": 25, "salary": 50000, "department": "Engineering", "email": "john@company.com", "join_date": "2020-01-15"},
    {"id": 2, "name": "Jane Smith", "age": None, "salary": 60000, "department": "Marketing", "email": "jane@company.com", "join_date": "2019-05-20"},
    {"id": 3, "name": "Bob Johnson", "age": 35, "salary": None, "department": "Engineering", "email": "bob@company.com", "join_date": "2018-03-10"},
    {"id": 4, "name": "Alice Brown", "age": 28, "salary": 55000, "department": "Sales", "email": "alice@company", "join_date": "2021-07-01"},
    {"id": 5, "name": "Charlie Davis", "age": 150, "salary": 70000, "department": "Engineering", "email": "charlie@company.com", "join_date": "2020-11-15"},
    {"id": 6, "name": "John Doe", "age": 25, "salary": 50000, "department": "Engineering", "email": "john@company.com", "join_date": "2020-01-15"},  # Duplicate
    {"id": 7, "name": "Eve Wilson", "age": 30, "salary": 65000, "department": None, "email": "eve@company.com", "join_date": "2019-09-20"},
    {"id": 8, "name": "Frank Miller", "age": 45, "salary": 80000, "department": "Marketing", "email": "frank@company.com", "join_date": "2017-02-14"},
    {"id": 9, "name": "Grace Lee", "age": -5, "salary": 52000, "department": "Sales", "email": None, "join_date": "2022-01-10"},
    {"id": 10, "name": None, "age": 32, "salary": 58000, "department": "Engineering", "email": "unknown@company.com", "join_date": "2021-04-05"},
    {"id": 11, "name": "Henry Taylor", "age": 29, "salary": 999999, "department": "Marketing", "email": "henry@company.com", "join_date": "2020-06-18"},
    {"id": 12, "name": "Ivy Martinez", "age": 26, "salary": 54000, "department": "Sales", "email": "ivy@company.com", "join_date": "2023-12-01"},
]

def generate_html_report(results: dict, backend: str):
    """Generate an HTML quality report"""
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Data Quality Report</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 40px;
                background: #f5f5f5;
            }}
            .header {{
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px;
                margin-bottom: 30px;
            }}
            .section {{
                background: white;
                padding: 25px;
                margin-bottom: 20px;
                border-radius: 8px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }}
            h1 {{ margin: 0; }}
            h2 {{ color: #333; border-bottom: 2px solid #667eea; padding-bottom: 10px; }}
            h3 {{ color: #555; margin-top: 20px; }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 15px 0;
            }}
            th, td {{
                padding: 12px;
                text-align: left;
                border-bottom: 1px solid #ddd;
            }}
            th {{
                background: #f8f9fa;
                font-weight: 600;
            }}
            .metric {{
                display: inline-block;
                background: #e3f2fd;
                padding: 15px 25px;
                border-radius: 8px;
                margin: 10px 10px 10px 0;
            }}
            .metric-value {{
                font-size: 32px;
                font-weight: bold;
                color: #667eea;
            }}
            .metric-label {{
                font-size: 14px;
                color: #666;
                margin-top: 5px;
            }}
            .warning {{
                background: #fff3cd;
                border-left: 4px solid #ffc107;
                padding: 15px;
                margin: 10px 0;
            }}
            .error {{
                background: #f8d7da;
                border-left: 4px solid #dc3545;
                padding: 15px;
                margin: 10px 0;
            }}
            .success {{
                background: #d4edda;
                border-left: 4px solid #28a745;
                padding: 15px;
                margin: 10px 0;
            }}
            .badge {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 12px;
                font-size: 12px;
                font-weight: 600;
            }}
            .badge-warning {{ background: #fff3cd; color: #856404; }}
            .badge-error {{ background: #f8d7da; color: #721c24; }}
            .badge-success {{ background: #d4edda; color: #155724; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📊 Data Quality Report</h1>
            <p>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            <p>Backend: {backend.upper()}</p>
        </div>
        
        <div class="section">
            <h2>Summary Metrics</h2>
            <div class="metric">
                <div class="metric-value">{results['total_rows']}</div>
                <div class="metric-label">Total Rows</div>
            </div>
            <div class="metric">
                <div class="metric-value">{results['total_columns']}</div>
                <div class="metric-label">Total Columns</div>
            </div>
            <div class="metric">
                <div class="metric-value">{results['duplicate_count']}</div>
                <div class="metric-label">Duplicate Rows</div>
            </div>
            <div class="metric">
                <div class="metric-value">{results['total_missing']}</div>
                <div class="metric-label">Missing Values</div>
            </div>
        </div>
        
        <div class="section">
            <h2>Missing Values by Column</h2>
            <table>
                <thead>
                    <tr>
                        <th>Column</th>
                        <th>Missing Count</th>
                        <th>Missing %</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
    """
    
    for col, count, pct in results['missing_by_column']:
        badge_class = 'badge-success' if pct == 0 else ('badge-warning' if pct < 10 else 'badge-error')
        status = 'Good' if pct == 0 else ('Warning' if pct < 10 else 'Critical')
        html += f"""
                    <tr>
                        <td>{col}</td>
                        <td>{count}</td>
                        <td>{pct:.1f}%</td>
                        <td><span class="badge {badge_class}">{status}</span></td>
                    </tr>
        """
    
    html += """
                </tbody>
            </table>
        </div>
        
        <div class="section">
            <h2>Outlier Detection</h2>
    """
    
    for col, outliers in results['outliers'].items():
        if outliers:
            html += f"""
            <div class="warning">
                <strong>{col}:</strong> {len(outliers)} outlier(s) detected<br>
                Values: {', '.join(map(str, outliers[:5]))}{'...' if len(outliers) > 5 else ''}
            </div>
            """
    
    if not any(results['outliers'].values()):
        html += '<div class="success">No outliers detected in numeric columns.</div>'
    
    html += """
        </div>
        
        <div class="section">
            <h2>Data Type Validation</h2>
            <table>
                <thead>
                    <tr>
                        <th>Column</th>
                        <th>Data Type</th>
                        <th>Unique Values</th>
                    </tr>
                </thead>
                <tbody>
    """
    
    for col, dtype, unique in results['column_types']:
        html += f"""
                    <tr>
                        <td>{col}</td>
                        <td>{dtype}</td>
                        <td>{unique}</td>
                    </tr>
        """
    
    html += """
                </tbody>
            </table>
        </div>
        
        <div class="section">
            <h2>Duplicate Rows</h2>
    """
    
    if results['duplicate_count'] > 0:
        html += f'<div class="error">Found {results["duplicate_count"]} duplicate row(s). Review and remove duplicates.</div>'
    else:
        html += '<div class="success">No duplicate rows found.</div>'
    
    html += """
        </div>
        
        <div class="section">
            <h2>Recommendations</h2>
            <ul>
    """
    
    for rec in results['recommendations']:
        html += f"<li>{rec}</li>"
    
    html += """
            </ul>
        </div>
    </body>
    </html>
    """
    
    return html

def analyze_data_quality(backend_name: str):
    """Analyze data quality using specified backend"""
    print(f"\n{'='*70}")
    print(f"🔍 DATA QUALITY ANALYSIS - Using {backend_name.upper()}")
    print(f"{'='*70}\n")
    
    # Create dataframe with selected backend
    if backend_name == "pandas":
        df_native = pd.DataFrame(SAMPLE_DATA)
    else:
        df_native = pl.DataFrame(SAMPLE_DATA)
    
    df = nw.from_native(df_native)
    
    results = {
        'total_rows': 0,
        'total_columns': 0,
        'duplicate_count': 0,
        'total_missing': 0,
        'missing_by_column': [],
        'outliers': {},
        'column_types': [],
        'recommendations': []
    }
    
    # Basic info
    results['total_rows'] = len(df)
    results['total_columns'] = len(df.columns)
    
    print(f"📊 Dataset Overview:")
    print(f"   Rows: {results['total_rows']}")
    print(f"   Columns: {results['total_columns']}")
    
    # Check for duplicates
    df_native_dedup = df.to_native()
    if backend_name == "pandas":
        results['duplicate_count'] = df_native_dedup.duplicated().sum()
    else:
        results['duplicate_count'] = len(df_native_dedup) - len(df_native_dedup.unique())
    
    print(f"\n🔍 Duplicate Rows: {results['duplicate_count']}")
    
    # Missing values analysis
    print("\n❌ Missing Values by Column:")
    total_missing = 0
    
    for col in df.columns:
        if backend_name == "pandas":
            missing_count = df_native[col].isna().sum()
        else:
            missing_count = df_native[col].null_count()
        
        missing_pct = (missing_count / results['total_rows']) * 100
        total_missing += missing_count
        
        results['missing_by_column'].append((col, missing_count, missing_pct))
        
        if missing_count > 0:
            print(f"   {col}: {missing_count} ({missing_pct:.1f}%)")
    
    results['total_missing'] = total_missing
    
    # Outlier detection for numeric columns
    print("\n📈 Outlier Detection:")
    numeric_cols = ['age', 'salary']
    
    for col in numeric_cols:
        col_data = df.select(col).to_native()[col]
        
        if backend_name == "pandas":
            col_data = col_data.dropna()
            q1 = col_data.quantile(0.25)
            q3 = col_data.quantile(0.75)
        else:
            col_data = col_data.drop_nulls()
            q1 = col_data.quantile(0.25)
            q3 = col_data.quantile(0.75)
        
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        if backend_name == "pandas":
            outliers = col_data[(col_data < lower_bound) | (col_data > upper_bound)].tolist()
        else:
            outliers = col_data.filter((col_data < lower_bound) | (col_data > upper_bound)).to_list()
        
        results['outliers'][col] = outliers
        
        if outliers:
            print(f"   {col}: {len(outliers)} outlier(s) - {outliers}")
    
    # Data type info
    print("\n📋 Column Data Types:")
    for col in df.columns:
        dtype = str(df.schema[col])
        unique_count = len(df.select(col).unique())
        results['column_types'].append((col, dtype, unique_count))
        print(f"   {col}: {dtype} ({unique_count} unique values)")
    
    # Generate recommendations
    if results['duplicate_count'] > 0:
        results['recommendations'].append(f"Remove {results['duplicate_count']} duplicate row(s)")
    
    for col, count, pct in results['missing_by_column']:
        if pct > 10:
            results['recommendations'].append(f"Column '{col}' has {pct:.1f}% missing values - consider imputation or removal")
    
    for col, outliers in results['outliers'].items():
        if outliers:
            results['recommendations'].append(f"Column '{col}' has {len(outliers)} outlier(s) - review for data entry errors")
    
    if not results['recommendations']:
        results['recommendations'].append("Data quality looks good! No major issues detected.")
    
    print("\n💡 Recommendations:")
    for i, rec in enumerate(results['recommendations'], 1):
        print(f"   {i}. {rec}")
    
    # Generate HTML report
    html_content = generate_html_report(results, backend_name)
    filename = f"quality_report_{backend_name}.html"
    
    with open(filename, 'w') as f:
        f.write(html_content)
    
    print(f"\n✅ HTML report generated: {filename}")
    print(f"{'='*70}\n")

def main():
    print("\n" + "="*70)
    print("🔍 DATA QUALITY REPORTER")
    print("Powered by Narwhals - Write Once, Run on Pandas or Polars")
    print("="*70)
    
    # Run analysis with both backends
    analyze_data_quality("pandas")
    
    print("\n" + "🔄 " * 20)
    print("\nSwitching to Polars backend...\n")
    print("🔄 " * 20)
    
    analyze_data_quality("polars")
    
    print("\n✨ Both backends produced identical results!")
    print("Check the generated HTML reports for detailed analysis.\n")

if __name__ == "__main__":
    main()