# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name webbrowser
%global full_version 1.2.4
%global pkgname webbrowser-1

Name:           rust-webbrowser-1
Version:        1.2.4
Release:        %autorelease
Summary:        Rust crate "webbrowser"
License:        MIT OR Apache-2.0
URL:            https://github.com/amodm/webbrowser-rs
#!RemoteAsset:  sha256:62c35be770821a214dbc362fc26908c853e776c0004294d0b10b8a6bad582f94
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

# objc2-app-kit is only used on macOS and is not packaged.
Patch2000:      2000-Cargo.toml-drop-the-macOS-only-objc2-app-kit-depende.patch

BuildRequires:  rust-rpm-macros

Requires:       crate(jni-0.22/default) >= 0.22.2
Requires:       crate(log-0.4) >= 0.4.0
Requires:       crate(ndk-context-0.1/default) >= 0.1.0
Requires:       crate(objc2-0.6/default) >= 0.6.0
Requires:       crate(objc2-foundation-0.3/nsarray) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsdictionary) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nserror) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsstring) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/nsurl) >= 0.3.0
Requires:       crate(objc2-foundation-0.3/std) >= 0.3.0
Requires:       crate(url-2/std) >= 2.0.0
Requires:       crate(web-sys-0.3/default) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/disable-wsl) = %{version}
Provides:       crate(%{pkgname}/hardened) = %{version}

%description
Source code for takopackized Rust crate "webbrowser"

%package     -n %{name}+wasm-console
Summary:        Open URLs in web browsers available on a platform - feature "wasm-console"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(web-sys-0.3/console) >= 0.3.0
Requires:       crate(web-sys-0.3/window) >= 0.3.0
Provides:       crate(%{pkgname}/wasm-console) = %{version}

%description -n %{name}+wasm-console
This metapackage enables feature "wasm-console" for the Rust webbrowser crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
