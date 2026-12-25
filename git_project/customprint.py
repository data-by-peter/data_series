class PrettyPrint:

    def __init__(self, title='Initialized successful', length=30):
        self.title = title
        self.length = length

    def pretty_header(self, title='', length=20):
        if title: self.title, self.length = title, length
        return f"{"-"*self.length} \n{self.title:^{self.length}} \n{"-"*self.length}"

    def pretty_list(self, a_list):
        max_length = max((len(item) for item in a_list)) if isinstance(max((len(item) for item in a_list)),int) else 10
        index = 0
        line = ""
        for item in a_list:
            index += 1
            line += f"{str(index)+".":>3} {item:<{max_length}} \n"
        return f"{line}"

    def pretty_summarizer(self, df_summary):
        line = ""

        if len(df_summary.get('volume', [])) > 8:
            line += self.pretty_header(f"{"State":<12} {"Trans_Volume":<15} {"Avg_Trans":<12} {"Count":^5}", 48)
            line += f"\n"
        else:
            line += self.pretty_header(f"{"Channel":<12} {"Trans_Volume":<15} {"Avg_Trans":<12} {"Count":^5}", 48)
            line += f"\n"

        for row in df_summary.itertuples(index=True):
            line += f"{row.Index:<12} ₦{row.volume:<14,.0f} ₦{row.avg:<12,.1f} {row.count:^5} \n"

        return f"{line}"

    def pretty_inspector(self, dataframe):
        length = max([len(item) for item in dataframe.columns.to_list()])+3
        index = 0
        line = ""
        missing = {}

        line += f"{self.pretty_header("ℹ About This Dataframe", 52)} \n"
        line += f"This dataframe has {dataframe.shape[0]} rows and {dataframe.shape[1]} columns \n"
        line += f"The dataframe has {dataframe.duplicated().sum() if dataframe.duplicated().sum() else "No"} duplicate records \n\n"

        line += f"{self.pretty_header(f"{"#":^3} {"Columns":<{length}} {"Dtype":<17} {"Missing":<7}",52)} \n"
        for record in dataframe.columns.to_list():
            index += 1
            line += f"{index:>2}. {record:<{length}} {str(dataframe[record].dtype):<17} {dataframe[record].isnull().sum():^7} \n"
            if dataframe[record].isnull().sum():
                missing[record] = dataframe[record].isnull().sum()

        if len(missing):
            id = 0
            line += f"{self.pretty_header("🔎 Missing Columns in Dataframe", 52)} \n"
            for col, count in missing.items():
                id += 1
                line += f"{id}. {col} has {count} missing values \n"

        return f"{line}"