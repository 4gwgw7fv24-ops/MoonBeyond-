import { Config } from "@remotion/cli/config";
Config.setVideoImageFormat("jpeg"); Config.setJpegQuality(95); Config.setOverwriteOutput(true); Config.setConcurrency(3); Config.setCrf(16);
Config.setBrowserExecutable(process.env.REMOTION_CHROME ?? "/opt/pw-browsers/chromium");
