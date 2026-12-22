class DeltaWriter:

    def __init__(self, mode="overwrite"):
        self.mode = mode

    def write_table(self, df, table):

        (df.write.format("delta").mode(self.mode).saveAsTable(table))

    def write_path(self, df, path):

        (df.write.format("delta").mode(self.mode).save(path))