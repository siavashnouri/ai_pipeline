from pipelines.etl_pipeline import etl
from argparse import ArgumentParser
parser = ArgumentParser()
import time
main_subparsers = parser.add_subparsers(
        dest="resource",
        required=True,
    )
pipeline_parser = main_subparsers.add_parser("pipeline", help="Pipeline functionality")
pipeline_subparsers = pipeline_parser.add_subparsers(
        dest="action",
        required=True
    )
run_parser = pipeline_subparsers.add_parser("run", help="Run pipeline")

run_parser.add_argument(
        "--config-file",
        required=True,
        type=str,
        help="Config file path (YML file) that contain pipeline input args"
    )
run_parser.add_argument(
        "--run-name",
        required=False,
        type=str,
        default=None,
        help="Config file path (YML file) that contain pipeline input args"
    )

run_parser.add_argument(
        "--enable-cache",
        required=False,
        type=bool,
        default=False,
        help="Config file path (YML file) that contain pipeline input args"
    )
def pipeline_run(config_file:str, run_name:str|None = None, enable_cache:bool=False):
    pipeline_runner = etl.with_options(config_path=config_file,enable_cache=enable_cache, run_name=f"{run_name}_{time.time()}")
    pipeline_runner()



if __name__ == "__main__":
    # subparsers = parser.add_subparsers(dest="command", required=True)
    args = parser.parse_args()
    if args.resource == "pipeline":
        if args.action == "run":
            pipeline_run(args.config_file, args.run_name)
    


# etl.with_options()
# etl.deploy(link=r"C:\Users\EXO\Documents\llm_engineering_handbook\full_project\data\artifact.json",deployment_name="etl_deployment",)
