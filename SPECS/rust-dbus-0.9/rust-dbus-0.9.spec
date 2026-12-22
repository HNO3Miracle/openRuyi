# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name dbus
%global full_version 0.9.10
%global pkgname dbus-0.9

Name:           rust-dbus-0.9
Version:        0.9.10
Release:        %autorelease
Summary:        Rust crate "dbus"
License:        Apache-2.0 OR MIT
URL:            https://github.com/diwic/dbus-rs
#!RemoteAsset:  sha256:21b3aa68d7e7abee336255bd7248ea965cc393f3e70411135a6f6a4b651345d4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(libc-0.2/default) >= 0.2.66
Requires:       crate(libdbus-sys-0.2/default) >= 0.2.7
Requires:       crate(windows-sys-0.59/default) >= 0.59.0
Requires:       crate(windows-sys-0.59/win32-networking-winsock) >= 0.59.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/no-string-validation) = %{version}
Provides:       crate(%{pkgname}/stdfd) = %{version}

%description
Source code for takopackized Rust crate "dbus"

%package     -n %{name}+futures
Summary:        Bindings to D-Bus, which is a bus commonly used on Linux for inter-process communication - feature "futures"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/futures-channel) = %{version}
Requires:       crate(%{pkgname}/futures-util) = %{version}
Provides:       crate(%{pkgname}/futures) = %{version}

%description -n %{name}+futures
This metapackage enables feature "futures" for the Rust dbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-channel
Summary:        Bindings to D-Bus, which is a bus commonly used on Linux for inter-process communication - feature "futures-channel"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-channel-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/futures-channel) = %{version}

%description -n %{name}+futures-channel
This metapackage enables feature "futures-channel" for the Rust dbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-executor
Summary:        Bindings to D-Bus, which is a bus commonly used on Linux for inter-process communication - feature "futures-executor"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-executor-0.3/default) >= 0.3.0
Provides:       crate(%{pkgname}/futures-executor) = %{version}

%description -n %{name}+futures-executor
This metapackage enables feature "futures-executor" for the Rust dbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+futures-util
Summary:        Bindings to D-Bus, which is a bus commonly used on Linux for inter-process communication - feature "futures-util"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(futures-util-0.3) >= 0.3.0
Provides:       crate(%{pkgname}/futures-util) = %{version}

%description -n %{name}+futures-util
This metapackage enables feature "futures-util" for the Rust dbus crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+vendored
Summary:        Bindings to D-Bus, which is a bus commonly used on Linux for inter-process communication - feature "vendored"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(libdbus-sys-0.2/vendored) >= 0.2.7
Provides:       crate(%{pkgname}/vendored) = %{version}

%description -n %{name}+vendored
This metapackage enables feature "vendored" for the Rust dbus crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
