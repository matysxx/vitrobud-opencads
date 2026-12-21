//! Fork-only ASCII DXF R12 export handlers, kept outside the large dispatcher.

use super::*;

impl OpenCADStudio {
    #[inline(never)]
    pub(in crate::app) fn update_dxf_r12_export(&mut self) -> Task<Message> {
        let i = self.active_tab;
        let filename = crate::io::export_dxf_r12::suggested_filename(
            self.tabs[i].current_path.as_deref(),
        );

        #[cfg(target_arch = "wasm32")]
        {
            match crate::io::export_dxf_r12::export_to_bytes(
                &self.tabs[i].scene.session.document,
            ) {
                Ok((bytes, report)) => {
                    crate::sys::download_bytes(&filename, &bytes);
                    self.command_line.push_output(
                        crate::tf!(
                            "EXPORTDXFR12: downloaded \"{filename}\" ({summary}).",
                            summary = report.summary()
                        )
                        .as_ref(),
                    );
                }
                Err(error) => self
                    .command_line
                    .push_error(crate::tf!("EXPORTDXFR12: {error}").as_ref()),
            }
            Task::none()
        }

        #[cfg(not(target_arch = "wasm32"))]
        Task::perform(
            async move {
                crate::sys::file_dialog()
                    .set_title("Export DXF R12 ASCII — Machine compatibility")
                    .set_file_name(filename)
                    .add_filter("DXF R12 ASCII", &["dxf"])
                    .add_filter("All Files", &["*"])
                    .save_file()
                    .await
                    .map(|handle| crate::sys::handle_path(&handle))
            },
            Message::DxfR12ExportPath,
        )
    }

    #[inline(never)]
    pub(in crate::app) fn update_dxf_r12_export_path(
        &mut self,
        path: std::path::PathBuf,
    ) -> Task<Message> {
        let snapshot = self.tabs[self.active_tab].scene.session.document.clone();
        let result_path = path.clone();
        Task::perform(
            async move { crate::io::export_dxf_r12::export_to_file(&snapshot, &result_path) },
            move |result| Message::DxfR12ExportFinished(path, Box::new(result)),
        )
    }

    #[inline(never)]
    pub(in crate::app) fn update_dxf_r12_export_finished(
        &mut self,
        path: std::path::PathBuf,
        result: Box<Result<crate::io::export_dxf_r12::ExportReport, String>>,
    ) -> Task<Message> {
        match *result {
            Ok(report) => self.command_line.push_output(
                crate::tf!(
                    "EXPORTDXFR12: exported to \"{}\" ({}).",
                    path.display(),
                    report.summary()
                )
                .as_ref(),
            ),
            Err(error) => self
                .command_line
                .push_error(crate::tf!("EXPORTDXFR12: {error}").as_ref()),
        }
        Task::none()
    }
}
