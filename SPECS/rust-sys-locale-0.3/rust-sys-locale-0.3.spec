# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sys-locale
%global full_version 0.3.2
%global pkgname sys-locale-0.3

Name:           rust-sys-locale-0.3
Version:        0.3.2
Release:        %autorelease
Summary:        Rust crate "sys-locale"
License:        MIT OR Apache-2.0
URL:            https://github.com/1Password/sys-locale
#!RemoteAsset:  sha256:8eab9a99a024a169fe8a903cf9d4a3b3601109bcc13bd9e3c6fff259138626c4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "sys-locale"

%package     -n %{name}+js
Summary:        Small and lightweight library to obtain the active system locale - feature "js"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/js-sys) = %{version}
Requires:       crate(%{pkgname}/wasm-bindgen) = %{version}
Requires:       crate(%{pkgname}/web-sys) = %{version}
Provides:       crate(%{pkgname}/js) = %{version}

%description -n %{name}+js
This metapackage enables feature "js" for the Rust sys-locale crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+js-sys
Summary:        Small and lightweight library to obtain the active system locale - feature "js-sys"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(js-sys-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/js-sys) = %{version}

%description -n %{name}+js-sys
This metapackage enables feature "js-sys" for the Rust sys-locale crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wasm-bindgen
Summary:        Small and lightweight library to obtain the active system locale - feature "wasm-bindgen"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(wasm-bindgen-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/wasm-bindgen) = %{version}

%description -n %{name}+wasm-bindgen
This metapackage enables feature "wasm-bindgen" for the Rust sys-locale crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+web-sys
Summary:        Small and lightweight library to obtain the active system locale - feature "web-sys"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-sys-0.3/default) >= 0.3.0
Requires:       crate(web-sys-0.3/navigator) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0
Requires:       crate(web-sys-0.3/workerglobalscope) >= 0.3.0
Requires:       crate(web-sys-0.3/workernavigator) >= 0.3.0
Provides:       crate(%{pkgname}/web-sys) = %{version}

%description -n %{name}+web-sys
This metapackage enables feature "web-sys" for the Rust sys-locale crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
