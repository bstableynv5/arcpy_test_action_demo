# Arcpy Test Action Demo

This repo shows example of desired arcpy github actions. Includes a simple toolbox and tool that contains an arcpy-using function under test.

### Goal
Be able to use github actions to run (at least) unit tests on `arcpy` using geoprocessing scripts and script tools.

Possibly a step like this:

```yaml
steps:
# Something **like** this that can set up an environment
# in which arcpy-using code can run unit tests.
# Should also allow additional packages to be installed
# with conda or pip (sometimes you need other things).
  - name: "Set arcpy env ${{ matrix.python-version}}"
    uses: esri/setup-arcpy-action@v1
    with:
      python-version: ${{ matrix.python-version}}
```

Though I think folks would also be perfectly happy if, for example, the ArcGIS Pro version was specified instead of the python version.
